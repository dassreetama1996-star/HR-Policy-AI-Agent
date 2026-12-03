
from database import get_connection


# Save a message in MySQL
def save_message(employee_id, role, content):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        query = """
        INSERT INTO chat_history
        (employee_id, role, content)
        VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (employee_id, role, content)
        )

        conn.commit()

    finally:
        cursor.close()
        conn.close()


# Load previous conversation
def load_history(employee_id, limit=10):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:

        query = """
        SELECT role, content
        FROM chat_history
        WHERE employee_id = %s
        ORDER BY message_id DESC
        LIMIT %s
        """

        cursor.execute(
            query,
            (employee_id, limit)
        )

        records = cursor.fetchall()

        return records[::-1]

    finally:
        cursor.close()
        conn.close()


# Delete conversation history
def clear_history(employee_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        query = """
        DELETE FROM chat_history
        WHERE employee_id = %s
        """

        cursor.execute(query, (employee_id,))

        conn.commit()

    finally:
        cursor.close()
        conn.close()
