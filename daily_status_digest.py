"""Twice-daily CETTP Tax Compliance status digest.

Configure as a Render Cron Job using UTC schedule: 0 5,14 * * *
(08:00 and 17:00 Africa/Dar_es_Salaam / EAT).
"""
from datetime import datetime, date
from zoneinfo import ZoneInfo

from app import (
    app, db, Case, CancellationTrack, TaxDeadline, EFDInvoiceRequest,
    InvestmentWHT, PortalEmailLog, _central_send_email, _notification_recipients,
)

TZ = ZoneInfo("Africa/Dar_es_Salaam")


def _fmt_date(value):
    return value.strftime("%d %b %Y") if value else "—"


def _age_days(created_at, today):
    if not created_at:
        return 0
    return max(0, (today - created_at.date()).days)


def _deadline_lines(items, today):
    lines = []
    for item in sorted(items, key=lambda x: (x.due_date, (x.obligation or "").lower())):
        delta = (item.due_date - today).days
        label = "OVERDUE" if delta < 0 else ("DUE TODAY" if delta == 0 else f"Due in {delta} day(s)")
        lines.append(
            f"- {item.obligation} | {item.tax_type} | {item.period} | "
            f"{_fmt_date(item.due_date)} | {label} | {item.status} | "
            f"Owner: {item.assigned_to or 'Unassigned'}"
        )
    return lines


def build_digest(now=None):
    now = now or datetime.now(TZ)
    today = now.date()
    with app.app_context():
        # Return deadlines include overdue items and all non-closed obligations due in 0-5 days.
        deadlines = TaxDeadline.query.filter(
            TaxDeadline.status.notin_(["Completed", "Not Applicable"]),
            TaxDeadline.due_date <= date.fromordinal(today.toordinal() + 5),
        ).order_by(TaxDeadline.due_date.asc()).all()
        overdue_deadlines = [x for x in deadlines if x.due_date < today]
        upcoming_deadlines = [x for x in deadlines if today <= x.due_date <= date.fromordinal(today.toordinal() + 5)]

        open_cases = Case.query.filter(Case.workflow_status != "Closed").order_by(Case.created_at.asc()).all()
        buckets = {"0-5 days": [], "6-10 days": [], "11-30 days": [], "Over 30 days": []}
        for case in open_cases:
            age = _age_days(case.created_at, today)
            key = "0-5 days" if age <= 5 else "6-10 days" if age <= 10 else "11-30 days" if age <= 30 else "Over 30 days"
            buckets[key].append((case, age))

        # Include cancellation tracker records not yet submitted/approved, including items not yet converted to a case.
        pending_tracker = CancellationTrack.query.filter(
            CancellationTrack.tra_status.notin_(["Approved", "Not Applicable"])
        ).order_by(CancellationTrack.created_at.asc()).all()

        pending_efd = EFDInvoiceRequest.query.filter(
            EFDInvoiceRequest.status.notin_(["Completed", "Rejected", "Deleted"])
        ).order_by(EFDInvoiceRequest.created_at.asc()).all()

        investments = InvestmentWHT.query.order_by(InvestmentWHT.maturity_date.asc()).all()
        wht_due = []
        for item in investments:
            filing_due = item.wht_filing_deadline
            maturity_delta = (item.maturity_date - today).days
            filing_delta = (filing_due - today).days
            is_open = item.outstanding_wht > 0 or not item.certificate_data
            if is_open and (0 <= maturity_delta <= 5 or 0 <= filing_delta <= 5 or filing_due < today or item.maturity_date <= today):
                wht_due.append((item, maturity_delta, filing_delta))

        slot = "Morning" if now.hour < 12 else "Evening"
        event_key = f"daily_status_digest_{today.isoformat()}_{slot.lower()}"
        already_sent = PortalEmailLog.query.filter_by(module="tax_status_digest", event_key=event_key, status="sent").first()
        if already_sent:
            return {"skipped": True, "reason": "Already sent for this time slot", "event_key": event_key}

        lines = [
            f"BRITAM CETTP — TAX COMPLIANCE {slot.upper()} STATUS",
            f"Snapshot: {now.strftime('%d %B %Y, %H:%M')} EAT",
            "",
            "1. RETURN & MANUAL DEADLINES",
            f"Overdue: {len(overdue_deadlines)} | Due within 5 days: {len(upcoming_deadlines)} | Total requiring attention: {len(deadlines)}",
        ]
        lines.extend(_deadline_lines(deadlines, today) or ["- No overdue or upcoming deadlines in the next 5 days."])

        lines.extend(["", "2. OPEN CANCELLATION / ENDORSEMENT CASES", f"Open cases: {len(open_cases)} | Cancellation tracker items not yet approved: {len(pending_tracker)}"])
        for label, rows in buckets.items():
            lines.append(f"{label}: {len(rows)}")
        aged = [(case, age) for rows in buckets.values() for case, age in rows]
        for case, age in sorted(aged, key=lambda pair: pair[1], reverse=True)[:25]:
            lines.append(f"- {case.reference} | {case.case_type} | {case.customer_name} | {case.workflow_status} | {age} days | Owner: {case.tax_owner or 'Unassigned'}")
        if not open_cases:
            lines.append("- No open workflow cases.")

        lines.extend(["", "3. PENDING EFD REQUESTS", f"Pending / unresolved requests: {len(pending_efd)}"])
        for item in pending_efd[:30]:
            age = _age_days(item.created_at, today)
            lines.append(f"- {item.reference} | {item.supplier_name} | {item.status} | {age} days outstanding | Initiator: {item.requester_name}")
        if not pending_efd:
            lines.append("- No pending EFD requests.")

        lines.extend(["", "4. INVESTMENT WITHHOLDING TAX", f"Items requiring follow-up: {len(wht_due)}"])
        for item, maturity_delta, filing_delta in wht_due[:30]:
            maturity_label = "matured" if maturity_delta < 0 else ("matures today" if maturity_delta == 0 else f"matures in {maturity_delta} day(s)")
            filing_label = "filing overdue" if filing_delta < 0 else ("filing due today" if filing_delta == 0 else f"filing due in {filing_delta} day(s)")
            lines.append(f"- {item.bank_name} | {item.nature} | Maturity: {_fmt_date(item.maturity_date)} ({maturity_label}) | WHT filing: {_fmt_date(item.wht_filing_deadline)} ({filing_label}) | Expected WHT: {item.expected_wht:,.2f} | Actual: {item.actual_wht:,.2f} | Outstanding: {item.outstanding_wht:,.2f} | {item.status}")
        if not wht_due:
            lines.append("- No investment WHT items due for action in this period.")

        lines.extend([
            "", "5. DAILY ACTION SUMMARY",
            f"Deadlines requiring attention: {len(deadlines)}",
            f"Open cancellation / endorsement cases: {len(open_cases)}",
            f"Pending EFD requests: {len(pending_efd)}",
            f"Investment WHT follow-ups: {len(wht_due)}",
            "", "Please update each item in CETTP when action is taken so the next snapshot reflects the latest position.",
            "This is an automated status snapshot generated from live CETTP records.",
        ])
        return {"skipped": False, "event_key": event_key, "subject": f"Tax Compliance {slot} Status | {today:%d %b %Y}", "body": "\n".join(lines)}


def run():
    now = datetime.now(TZ)
    with app.app_context():
        recipients = _notification_recipients()
        if not recipients:
            # Keep investment notifications on the same Tax Compliance distribution if configured separately.
            import os
            raw = os.environ.get("CETTP_INVESTMENT_WHT_EMAIL", "").strip()
            recipients = [x.strip() for x in raw.replace(";", ",").split(",") if x.strip()]
        if not recipients:
            print("Daily status digest not sent: CETTP_TAX_COMPLIANCE_EMAIL is not configured.")
            return
        result = build_digest(now)
        if result.get("skipped"):
            print(result)
            return
        ok, error = _central_send_email(
            "tax_status_digest", result["event_key"], result["subject"],
            result["body"], recipients=recipients,
        )
        print(f"Daily status digest: slot={'morning' if now.hour < 12 else 'evening'}, sent={ok}, error={error or ''}")


if __name__ == "__main__":
    run()
