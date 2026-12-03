
from authorization import can_access_employee

employee = {"employee_id": "EMP071"}
manager = {"employee_id": "EMP072"}
hr_admin = {"employee_id": "EMP073"}

test_cases = [
    (employee, "EMP071", True),
    (employee, "EMP072", False),
    (employee, "EMP073", False),

    (manager, "EMP071", True),
    (manager, "EMP072", True),
    (manager, "EMP073", False),

    (hr_admin, "EMP071", True),
    (hr_admin, "EMP072", True),
    (hr_admin, "EMP073", True)
]

for user, target, expected in test_cases:

    result = can_access_employee(user, target)

    print(
        user["employee_id"],
        "->",
        target,
        "| Allowed:",
        result
    )

    assert result == expected, "Authorization test failed"

print("\nAll authorization tests passed.")
