
from hr_tools import run_query


def can_access_employee(current_user, target_employee_id):

    employee_id = current_user["employee_id"]

    # Verify the logged-in user's current role
    users = run_query(
        """
        SELECT employee_id, role
        FROM users
        WHERE employee_id = %s
        AND is_active = TRUE
        """,
        (employee_id,)
    )

    if not users:
        return False

    role = users[0]["role"]

    # Verify that the target account is active
    target_users = run_query(
        """
        SELECT employee_id, manager_id
        FROM users
        WHERE employee_id = %s
        AND is_active = TRUE
        """,
        (target_employee_id,)
    )

    if not target_users:
        return False

    # Users can access their own records
    if employee_id == target_employee_id:
        return True

    # HR can access all active user records
    if role == "HR":
        return True

    # Managers can access direct reports
    if role == "Manager":
        return target_users[0]["manager_id"] == employee_id

    # Deny all other requests
    return False
