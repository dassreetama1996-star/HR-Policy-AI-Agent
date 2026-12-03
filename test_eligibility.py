from eligibility import check_eligibility
import json

result = check_eligibility(
    employee_id="EMP071",
    leave_type="Casual Leave",
    start_date="2026-08-17",
    end_date="2026-08-19",
    request_date="2026-08-12"
)

print(json.dumps(result, indent=4))