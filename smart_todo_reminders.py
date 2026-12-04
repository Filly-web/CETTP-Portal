"""Scheduled Smart to Do List email reminders. Run from a Render Cron Job."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from app import app, db, CETTPUser, SmartTodoTask, SmartTodoDayName, _central_send_email

TZ = ZoneInfo("Africa/Dar_es_Salaam")

def day_names():
    defaults = {0: "Mapambano", 1: "Canuth", 2: "Winning Wednesday", 3: "Thunder Thursday",
                4: "Focus Friday", 5: "Reset Saturday", 6: "Sunday Reflection"}
    for row in SmartTodoDayName.query.all():
        defaults[row.weekday] = row.nickname
    return defaults

def send_user(user, subject, body, event_key):
    if user.email:
        return _central_send_email("smart_to_do_list", event_key, subject, body,
                                   recipients=[user.email], reference_id=user.id)
    return False, "User has no email address"

with app.app_context():
    now_local = datetime.now(TZ)
    now_utc = datetime.utcnow()
    names = day_names()
    users = CETTPUser.query.filter(CETTPUser.active.is_(True), CETTPUser.role.in_(["tax", "admin"])).all()

    # Morning prompt: one message per active Tax Compliance/Administrator at 08:00 EAT.
    if now_local.hour == 8 and now_local.minute == 0:
        nickname = names.get(now_local.weekday(), now_local.strftime("%A"))
        for user in users:
            send_user(user, f"Smart to Do List – {now_local.strftime('%A')} ({nickname})",
                      f"Good morning {user.full_name},\n\nWelcome to {nickname}!\n\nPlease log in to CETTP and enter your planned activities for today. Prioritise your work and update each task as it is completed.\n\nSmart to Do List – Plan your day. Track your progress. Get things done.",
                      f"morning_prompt_{now_local.date().isoformat()}")

    # Repeated reminders: first after 2 hours, then every 2 hours while still pending.
    due_tasks = SmartTodoTask.query.filter_by(status="Pending").filter(
        SmartTodoTask.created_at <= now_utc - timedelta(hours=2)).all()
    for task in due_tasks:
        if task.last_reminded_at and task.last_reminded_at > now_utc - timedelta(hours=2):
            continue
        user = next((u for u in users if u.id == task.user_id), None)
        if not user:
            continue
        age_hours = max(2, int((now_utc - task.created_at).total_seconds() // 3600))
        ok, error = send_user(user, "Reminder: Smart to Do List – Task still pending",
            f"Hello {user.full_name},\n\nThis is a reminder that the following task is still pending:\n\n{task.task_text}\nPriority: {task.priority}\nPlanned date: {task.planned_date:%d %B %Y}\nTime since added: approximately {age_hours} hours\n\nPlease update the task in CETTP. Reminders will continue every two hours until you mark it Completed.",
            f"task_reminder_{task.id}_{now_utc.strftime('%Y%m%d%H%M')}")
        if ok:
            task.last_reminded_at = now_utc
            task.reminder_count = (task.reminder_count or 0) + 1
            db.session.commit()

    # Evening snapshot at 17:00 EAT, sent individually to each user.
    if now_local.hour == 17 and now_local.minute == 0:
        for user in users:
            todays = SmartTodoTask.query.filter_by(user_id=user.id, planned_date=now_local.date()).all()
            completed = sum(1 for t in todays if t.status == "Completed")
            pending = sum(1 for t in todays if t.status == "Pending")
            carried = SmartTodoTask.query.filter_by(user_id=user.id, status="Pending").filter(
                SmartTodoTask.planned_date < now_local.date()).count()
            pending_lines = "\n".join(f"- {t.task_text} ({t.priority})" for t in todays if t.status == "Pending") or "- None"
            body = (f"Good afternoon {user.full_name},\n\nYour Smart to Do List update for {now_local:%A, %d %B %Y}:\n"
                    f"Planned today: {len(todays)}\nCompleted: {completed}\nPending: {pending}\nCarried forward from earlier days: {carried}\n\n"
                    f"Pending activities:\n{pending_lines}\n\nPlease update your list before the end of the day.")
            send_user(user, "Smart to Do List – Daily progress summary", body,
                      f"evening_summary_{now_local.date().isoformat()}")
