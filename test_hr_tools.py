from hr_tools import get_leave_history
from hr_tools import get_approved_leaves

employee_id = "EMP071"

print("\n--- LEAVE HISTORY ---")

history = get_leave_history(employee_id)

for record in history:
    print(record)


print("\n--- APPROVED LEAVES IN 2026 ---")

approved = get_approved_leaves(employee_id, 2026)

for record in approved:
    print(record)

print("\nHR retrieval tools working successfully")

def get_pending_leaves(employee_id):

    query = """
    SELECT request_id, leave_type, request_date,
           start_date, end_date, leave_days, status
    FROM leave_requests
    WHERE employee_id = %s
    AND status = 'Pending'
    ORDER BY request_date DESC
    """

    return run_query(query, (employee_id,))


def get_leave_balance(employee_id, year):

    query = """
    WITH ranked_leaves AS (
        SELECT leave_type, balance_after, decision_date,
               ROW_NUMBER() OVER (
                   PARTITION BY leave_type
                   ORDER BY decision_date DESC,
                            request_id DESC
               ) AS rn
        FROM leave_requests
        WHERE employee_id = %s
        AND YEAR(start_date) = %s
        AND status = 'Approved'
        AND decision_date IS NOT NULL
    )

    SELECT leave_type,
           balance_after AS recorded_balance,
           decision_date AS balance_date
    FROM ranked_leaves
    WHERE rn = 1
    """

    return run_query(query, (employee_id, year))