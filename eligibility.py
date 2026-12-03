from datetime import date, timedelta
from hr_tools import run_query


def count_working_days(start, end):

    days = 0
    current = start

    while current <= end:

        if current.weekday() < 5:
            days += 1

        current += timedelta(days=1)

    return days


def check_eligibility(
    employee_id,
    leave_type,
    start_date,
    end_date,
    request_date
):

    try:
        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)
        requested = date.fromisoformat(request_date)

    except ValueError:
        return {"error": "Invalid date format. Use YYYY-MM-DD."}

    issues = []
    warnings = []

    if end < start:
        return {"error": "Invalid date range"}

    rules = run_query(
        "SELECT * FROM leave_policy WHERE leave_type = %s",
        (leave_type,)
    )

    if not rules:
        return {"error": "Invalid leave type"}

    rule = rules[0]

    leave_days = count_working_days(start, end)

    notice_days = (start - requested).days

    if leave_days == 0:
        issues.append("No working days requested.")

    if leave_days > rule["maximum_days"]:
        issues.append(
            "Exceeds standard maximum leave duration."
        )

    if notice_days < rule["minimum_notice"]:
        issues.append(
            "Required notice period not met."
        )

    if leave_type == "Sick Leave" and notice_days > 2:
        issues.append(
            "Sick leave requested too far in advance."
        )

    overlaps = run_query(
        """
        SELECT request_id
        FROM leave_requests
        WHERE employee_id = %s
        AND status IN ('Approved', 'Pending')
        AND start_date <= %s
        AND end_date >= %s
        """,
        (employee_id, end, start)
    )

    if overlaps:
        issues.append(
            "Overlapping leave request exists."
        )

    if leave_type == "Sick Leave" and leave_days > 2:
        warnings.append(
            "Medical certificate required."
        )

    warnings.append(
        "HR must verify available leave balance."
    )

    warnings.append(
        "Public holidays have not been excluded."
    )

    return {
        "employee_id": employee_id,
        "leave_type": leave_type,
        "working_days_estimate": leave_days,
        "notice_days": notice_days,
        "preliminary_checks_passed": len(issues) == 0,
        "issues": issues,
        "warnings": warnings,
        "approval_status": "Requires HR review"
    }