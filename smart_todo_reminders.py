"""Smart To Do List scheduled notifications.

Can be called by an external scheduler through the secure CETTP endpoint;
no Render Cron Job or separate worker process is required.
"""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from app import (
    app, db, CETTPUser, SmartTodoTask, SmartTodoDayName, PortalEmailLog,
    _central_send_email, TaxDeadline, Case, EFDInvoiceRequest, InvestmentWHT, BankReconException,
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
    # Smart To Do and unified daily management digest are centrally delivered
    # to the designated Tax Compliance recipient, not to each user's profile email.
    return _central_send_email(
        "smart_to_do_list", event_key, subject, body,
        recipients=["faugusti@britam.co.tz"], reference_id=user.id,
    )


def _management_digest(user, now_local, period_label):
    """Build a read-only operational snapshot from existing CETTP records."""
    today = now_local.date()
    horizon = today + timedelta(days=5)
    deadlines = TaxDeadline.query.filter(
        TaxDeadline.due_date <= horizon,
        ~TaxDeadline.status.in_(["Completed", "Not Applicable"]),
    ).order_by(TaxDeadline.due_date.asc()).limit(30).all()
    overdue = [d for d in deadlines if d.due_date < today]
    due_soon = [d for d in deadlines if today <= d.due_date <= horizon]

    open_cases = Case.query.filter(Case.workflow_status != "Closed").order_by(Case.created_at.asc()).limit(30).all()
    efd_pending = EFDInvoiceRequest.query.filter(
        ~EFDInvoiceRequest.status.in_(["Completed", "Processed", "Closed"])
    ).order_by(EFDInvoiceRequest.created_at.asc()).limit(30).all()
    wht_due = InvestmentWHT.query.filter(
        InvestmentWHT.maturity_date <= horizon
    ).order_by(InvestmentWHT.maturity_date.asc()).limit(30).all()
    unresolved = BankReconException.query.filter(
        ~BankReconException.status.in_(["Resolved", "Closed", "Completed"])
    ).order_by(BankReconException.created_at.asc()).limit(30).all()

    lines = [
        f"CETTP DAILY MANAGEMENT DIGEST – {period_label}",
        f"Prepared: {now_local:%A, %d %B %Y %I:%M %p} EAT", "",
        "1. TAX CALENDAR – OVERDUE / DUE WITHIN 5 DAYS",
        f"Overdue: {len(overdue)} | Due within 5 days: {len(due_soon)}",
    ]
    if deadlines:
        for d in deadlines:
            flag = "OVERDUE" if d.due_date < today else "UPCOMING"
            lines.append(f"- {flag}: {d.obligation} | {d.tax_type} | due {d.due_date:%d %b %Y} | {d.status} | Owner: {d.assigned_to or 'Unassigned'}")
    else:
        lines.append("- No outstanding tax-calendar deadlines within this reporting window.")

    lines += ["", "2. PENDING CANCELLATION / ENDORSEMENT CASES", f"Open cases: {len(open_cases)}"]
    if open_cases:
        for c in open_cases:
            age = max(0, (today - c.created_at.date()).days) if c.created_at else 0
            lines.append(f"- {c.reference} | {c.customer_name} | {c.workflow_status} | {age} days old | Owner: {c.tax_owner or 'Unassigned'}")
    else: lines.append("- No open cases.")

    lines += ["", "3. PENDING EFD REQUESTS", f"Pending requests: {len(efd_pending)}"]
    if efd_pending:
        for e in efd_pending:
            age = max(0, (today - e.created_at.date()).days) if e.created_at else 0
            lines.append(f"- {e.reference} | {e.supplier_name} | {e.status} | {age} days old | Initiator: {e.requester_name}")
    else: lines.append("- No pending EFD requests.")

    lines += ["", "4. INVESTMENT WHT – MATURITIES / OUTSTANDING CERTIFICATES", f"Maturities through {horizon:%d %b %Y}: {len(wht_due)}"]
    for w in wht_due:
        lines.append(f"- {w.bank_name} | maturity {w.maturity_date:%d %b %Y} | WHT expected {w.expected_wht:,.2f} | actual {w.actual_wht:,.2f} | {w.status}")
    if not wht_due: lines.append("- No investments maturing within the next 5 days.")
    matured_open = InvestmentWHT.query.filter(InvestmentWHT.maturity_date <= today).all()
    outstanding = [w for w in matured_open if w.outstanding_wht > 0 or not w.certificate_data]
    lines.append(f"Matured investments requiring WHT/certificate follow-up: {len(outstanding)}")

    lines += ["", "5. UNRESOLVED RECONCILIATION / OTHER TRACKED ISSUES", f"Open reconciliation exceptions: {len(unresolved)}"]
    for x in unresolved:
        age = max(0, (today - x.created_at.date()).days) if x.created_at else 0
        lines.append(f"- {x.category} | {x.status} | {age} days old | Responsible: {x.responsible_officer or 'Unassigned'} | Due: {x.expected_resolution_date or 'Not set'}")
    if not unresolved: lines.append("- No open bank-reconciliation exceptions.")

    lines += ["", "6. SMART TO DO LIST"]
    tasks = SmartTodoTask.query.filter_by(user_id=user.id, planned_date=today).all()
    completed = sum(1 for t in tasks if t.status == "Completed")
    pending = sum(1 for t in tasks if t.status == "Pending")
    lines.append(f"Planned: {len(tasks)} | Completed: {completed} | Pending: {pending} | Completion: {(completed / len(tasks) * 100):.0f}%" if tasks else "No tasks entered for today yet.")
    if pending:
        for t in tasks:
            if t.status == "Pending": lines.append(f"- PENDING: {t.task_text} ({t.priority})")
    closing = ("Please log in to CETTP and enter/update your planned activities for today." if now_local.hour == 8 else "Please update completed activities and provide follow-up on anything still outstanding before the end of the day.")
    lines += ["", closing, "Please keep task statuses, tax deadlines, cases, EFD requests and reconciliation exceptions current in CETTP.", "CETTP Tax Compliance"]
    return "\n".join(lines)


def send_management_digests(now_local):
    """Send a once-per-user morning/evening management digest, idempotently."""
    slot = "morning" if now_local.hour == 8 else "evening"
    users = CETTPUser.query.filter(
        CETTPUser.active.is_(True), CETTPUser.role.in_(["tax", "admin"])
    ).all()
    sent = 0
    for user in users:
        event_key = f"management_digest_{slot}_{now_local.date().isoformat()}_{user.id}"
        if _already_sent(event_key, user.id):
            continue
        body = _management_digest(user, now_local, "Morning overview" if slot == "morning" else "Evening overview")
        ok, _ = send_user(user, f"CETTP Daily Management Digest – {slot.title()} Overview", body, event_key)
        if ok: sent += 1
    return sent


def run_smart_todo_reminders(now_utc=None):
    """Process all due Smart To Do emails once; safe for repeated scheduler calls."""
    now_utc = now_utc or datetime.utcnow()
    now_local = now_utc.replace(tzinfo=ZoneInfo("UTC")).astimezone(TZ)
    names = day_names()
    users = CETTPUser.query.filter(
        CETTPUser.active.is_(True), CETTPUser.role.in_(["tax", "admin"])
    ).all()
    stats = {"users": len(users), "morning": 0, "task_reminders": 0, "evening": 0}

    # Morning planning prompt is included in the unified management digest below.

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

    # Evening task progress is included in the unified management digest below.

    # Unified portal overview is sent at the same morning/evening checkpoints.
    if now_local.hour in (8, 17):
        stats["management_digest"] = send_management_digests(now_local)
    return stats
