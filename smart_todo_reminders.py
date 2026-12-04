"""Smart To Do List scheduled notifications.

Can be called by an external scheduler through the secure CETTP endpoint;
no Render Cron Job or separate worker process is required.
"""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from app import (
    app, db, CETTPUser, SmartTodoTask, SmartTodoDayName, PortalEmailLog,
    _central_send_email,
)

TZ = ZoneInfo("Africa/Dar_es_Salaam")


def day_names():
    defaults = {
        0: "Mapambano", 1: "Canuth", 2: "Winning Wednesday",
        3: "Thunder Thursday", 4: "Focus Friday",
        5: "Reset Saturday", 6: "Sunday Reflection",
    }
    for row in SmartTodoDayName.query.all():
        defaults[row.weekday] = row.nickname
    return defaults


def _already_sent(event_key, user_id):
    return PortalEmailLog.query.filter_by(
        module="smart_to_do_list", event_key=event_key,
        reference_id=user_id, status="sent",
    ).first() is not None


def send_user(user, subject, body, event_key):
    if not user.email:
        return False, "User has no email address"
    return _central_send_email(
        "smart_to_do_list", event_key, subject, body,
        recipients=[user.email], reference_id=user.id,
    )


def run_smart_todo_reminders(now_utc=None):
    """Process all due Smart To Do emails once; safe for repeated scheduler calls."""
    now_utc = now_utc or datetime.utcnow()
    now_local = now_utc.replace(tzinfo=ZoneInfo("UTC")).astimezone(TZ)
    names = day_names()
    users = CETTPUser.query.filter(
        CETTPUser.active.is_(True), CETTPUser.role.in_(["tax", "admin"])
    ).all()
    stats = {"users": len(users), "morning": 0, "task_reminders": 0, "evening": 0}

    # Morning prompt: one successful email per user per local calendar day.
    if now_local.hour == 8:
        nickname = names.get(now_local.weekday(), now_local.strftime("%A"))
        for user in users:
            event_key = f"morning_prompt_{now_local.date().isoformat()}_{user.id}"
            if _already_sent(event_key, user.id):
                continue
            ok, _ = send_user(
                user, f"Smart to Do List – {now_local.strftime('%A')} ({nickname})",
                f"Good morning {user.full_name},\n\nWelcome to {nickname}!\n\nPlease log in to CETTP and enter your planned activities for today. Prioritise your work and update each task as it is completed.\n\nSmart to Do List – Plan your day. Track your progress. Get things done.",
                event_key,
            )
            if ok:
                stats["morning"] += 1

    # Repeated reminders: first two hours after creation, then every two hours.
    due_tasks = SmartTodoTask.query.filter_by(status="Pending").filter(
        SmartTodoTask.created_at <= now_utc - timedelta(hours=2)
    ).all()
    user_by_id = {u.id: u for u in users}
    for task in due_tasks:
        if task.last_reminded_at and task.last_reminded_at > now_utc - timedelta(hours=2):
            continue
        user = user_by_id.get(task.user_id)
        if not user:
            continue
        age_hours = max(2, int((now_utc - task.created_at).total_seconds() // 3600))
        event_key = f"task_reminder_{task.id}_{now_utc.strftime('%Y%m%d%H%M')}"
        ok, _ = send_user(
            user, "Reminder: Smart to Do List – Task still pending",
            f"Hello {user.full_name},\n\nThis is a reminder that the following task is still pending:\n\n{task.task_text}\nPriority: {task.priority}\nPlanned date: {task.planned_date:%d %B %Y}\nTime since added: approximately {age_hours} hours\n\nPlease update the task in CETTP. Reminders will continue every two hours until you mark it Completed.",
            event_key,
        )
        if ok:
            task.last_reminded_at = now_utc
            task.reminder_count = (task.reminder_count or 0) + 1
            db.session.commit()
            stats["task_reminders"] += 1

    # Evening snapshot: one successful email per user per local calendar day.
    if now_local.hour == 17:
        for user in users:
            event_key = f"evening_summary_{now_local.date().isoformat()}_{user.id}"
            if _already_sent(event_key, user.id):
                continue
            todays = SmartTodoTask.query.filter_by(
                user_id=user.id, planned_date=now_local.date()
            ).all()
            completed = sum(1 for t in todays if t.status == "Completed")
            pending = sum(1 for t in todays if t.status == "Pending")
            carried = SmartTodoTask.query.filter_by(
                user_id=user.id, status="Pending"
            ).filter(SmartTodoTask.planned_date < now_local.date()).count()
            pending_lines = "\n".join(
                f"- {t.task_text} ({t.priority})" for t in todays if t.status == "Pending"
            ) or "- None"
            body = (
                f"Good afternoon {user.full_name},\n\nYour Smart to Do List update for {now_local:%A, %d %B %Y}:\n"
                f"Planned today: {len(todays)}\nCompleted: {completed}\nPending: {pending}\n"
                f"Carried forward from earlier days: {carried}\n\nPending activities:\n{pending_lines}\n\n"
                "Please update your list before the end of the day."
            )
            ok, _ = send_user(user, "Smart to Do List – Daily progress summary", body, event_key)
            if ok:
                stats["evening"] += 1

    return stats
