from database import get_connection


def run_query(query, params=()):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query, params)
        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


def get_leave_history(employee_id):

    query = """
    SELECT request_id, leave_type, start_date,
           end_date, leave_days, status, manager_remark
    FROM leave_requests
    WHERE employee_id = %s
    ORDER BY request_date DESC
    """

    return run_query(query, (employee_id,))


def get_approved_leaves(employee_id, year):

    query = """
    SELECT leave_type,
           SUM(leave_days) AS approved_days
    FROM leave_requests
    WHERE employee_id = %s
    AND YEAR(start_date) = %s
    AND status = 'Approved'
    GROUP BY leave_type
    """

    return run_query(query, (employee_id, year))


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