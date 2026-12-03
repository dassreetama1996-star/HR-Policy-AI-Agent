
from database import get_connection


def log_event(
    trace_id,
    employee_id,
    event_type,
    tool_name=None,
    execution_time_ms=0,
    input_tokens=0,
    output_tokens=0,
    estimated_cost_usd=None,
    status="Success"
):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        query = """
        INSERT INTO agent_logs (
            trace_id,
            employee_id,
            event_type,
            tool_name,
            execution_time_ms,
            input_tokens,
            output_tokens,
            estimated_cost_usd,
            status
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(query, (
            trace_id,
            employee_id,
            event_type,
            tool_name,
            execution_time_ms,
            input_tokens,
            output_tokens,
            estimated_cost_usd,
            status
        ))

        conn.commit()

    finally:
        cursor.close()
        conn.close()
