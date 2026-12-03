
from authorization import can_access_employee

from hr_tools import (
    get_leave_history,
    get_approved_leaves,
    get_pending_leaves,
    get_leave_balance
)

from eligibility import check_eligibility
from datetime import datetime
from zoneinfo import ZoneInfo


def execute_secure_tool(
    current_user,
    tool_name,
    target_employee_id,
    arguments=None
):

    if arguments is None:
        arguments = {}

    # Check authorization
    if not can_access_employee(
        current_user,
        target_employee_id
    ):

        return {
            "error": "Access denied",
            "message": "You are not authorized to access these records."
        }

    # Retrieve leave history
    if tool_name == "get_leave_history":

        return get_leave_history(target_employee_id)

    # Retrieve approved leaves
    elif tool_name == "get_approved_leaves":

        return get_approved_leaves(
            target_employee_id,
            arguments["year"]
        )

    # Retrieve pending leaves
    elif tool_name == "get_pending_leaves":

        return get_pending_leaves(target_employee_id)

    # Retrieve recorded leave balance
    elif tool_name == "get_leave_balance":

        return get_leave_balance(
            target_employee_id,
            arguments["year"]
        )

    # Check leave eligibility
    elif tool_name == "check_eligibility":

        if target_employee_id != current_user["employee_id"]:
            return {
                "error": "Access denied",
                "message": "You can only check your own leave eligibility."
            }

        today = datetime.now(
            ZoneInfo("Asia/Kolkata")
        ).date().isoformat()

        return check_eligibility(
            employee_id=target_employee_id,
            leave_type=arguments["leave_type"],
            start_date=arguments["start_date"],
            end_date=arguments["end_date"],
            request_date=today
        )

    return {"error": "Unknown tool"}
