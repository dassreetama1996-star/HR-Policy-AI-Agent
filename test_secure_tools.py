
from secure_tools import execute_secure_tool

employee = {"employee_id": "EMP071"}

# Test 1: Access own records
result = execute_secure_tool(
    employee,
    "get_leave_history",
    "EMP071"
)

print("\nOwn records:", result)

assert isinstance(result, list) and len(result) > 0, (
    "Own records retrieval failed"
)

# Test 2: Access another employee's records
result = execute_secure_tool(
    employee,
    "get_leave_history",
    "EMP072"
)

print("\nOther employee's records:", result)

assert result.get("error") == "Access denied"

print("\nAll secure tool tests passed.")
