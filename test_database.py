from database import get_connection

connection = get_connection()
cursor = connection.cursor(dictionary=True)

cursor.execute(
    "SELECT * FROM leave_requests WHERE employee_id = %s",
    ("EMP071",)
)

records = cursor.fetchall()

for record in records:
    print(record)

cursor.close()
connection.close()

print("Database connection successful")