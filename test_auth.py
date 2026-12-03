
from auth import authenticate
from getpass import getpass

print("HR Policy Agent - Login Test")
print("----------------------------")

username = input("Enter username: ")
password = getpass("Enter password: ")

user = authenticate(username, password)

if user:

    print("\nLogin successful!")
    print("Employee ID:", user["employee_id"])
    print("Username:", user["username"])
    print("Role:", user["role"])

else:

    print("\nInvalid username or password.")
