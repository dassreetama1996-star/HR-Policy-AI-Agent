
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_leave_history",
            "description": "Retrieve employee leave history and decisions.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_approved_leaves",
            "description": "Get total approved leave days by leave type for a specific year.",
            "parameters": {
                "type": "object",
                "properties": {
                    "year": {
                        "type": "integer",
                        "description": "Year to retrieve approved leaves for"
                    }
                },
                "required": ["year"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_pending_leaves",
            "description": "Retrieve pending leave requests.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_leave_balance",
            "description": "Retrieve historical recorded leave balances for a specific year.",
            "parameters": {
                "type": "object",
                "properties": {
                    "year": {
                        "type": "integer",
                        "description": "Year to retrieve recorded balances for"
                    }
                },
                "required": ["year"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "check_eligibility",
            "description": "Perform preliminary eligibility checks for the logged-in user's own proposed leave request.",
            "parameters": {
                "type": "object",
                "properties": {
                    "leave_type": {
                        "type": "string",
                        "enum": [
                            "Casual Leave",
                            "Earned Leave",
                            "Sick Leave"
                        ]
                    },
                    "start_date": {
                        "type": "string",
                        "description": "YYYY-MM-DD"
                    },
                    "end_date": {
                        "type": "string",
                        "description": "YYYY-MM-DD"
                    }
                },
                "required": [
                    "leave_type",
                    "start_date",
                    "end_date"
                ],
                "additionalProperties": False
            }
        }
    }
]


# Add target employee ID to every tool
for tool in tools:

    parameters = tool["function"]["parameters"]

    parameters["properties"]["target_employee_id"] = {
        "type": "string",
        "description": (
            "Employee ID whose records are requested. "
            "Use 'self' for the logged-in user. "
            "Eligibility checks must use 'self'."
        )
    }

    parameters["required"].append(
        "target_employee_id"
    )
