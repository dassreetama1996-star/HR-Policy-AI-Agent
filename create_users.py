
from database import get_connection
from auth import hash_password
from getpass import getpass


def create_users():

    accounts = [
        ("EMP072", "manager", "Manager", None),
        ("EMP073", "hradmin", "HR", None),
        ("EMP071", "employee", "Employee", "EMP072")
    ]

    users = []

    for employee_id, username, role, manager_id in accounts:

        print("\nCreating account:", username)

        password = getpass("Set password: ")
        confirm = getpass("Confirm password: ")

        if password != confirm:
            print("Passwords do not match.")
            return

        if len(password) < 8:
            print("Password must contain at least 8 characters.")
            return

        users.append((
            employee_id,
            username,
            hash_password(password),
            role,
            manager_id
        ))

    conn = get_connection()
    cursor = conn.cursor()

    try:

        query = """
        INSERT INTO users (
            employee_id,
            username,
            password_hash,
            role,
            manager_id
        )
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.executemany(query, users)

        conn.commit()

        print("\nAll three users created successfully!")

    except Exception as error:

        conn.rollback()
        print("Error:", error)

    finally:

        cursor.close()
        conn.close()


if __name__ == "__main__":
    create_users()
