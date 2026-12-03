
# HR Policy AI Agent

## Project Overview

The HR Policy AI Agent is an AI-powered employee leave
assistant designed to automate HR policy-related queries,
retrieve employee leave records and perform preliminary
leave eligibility checks.

The system combines a Knowledge Agent and an Autonomous
Agent using Groq AI, Python, MySQL and Streamlit.

## Project Objectives

- Automate HR leave policy-related queries.
- Retrieve employee-specific leave information.
- Reduce repetitive HR enquiries.
- Perform preliminary leave eligibility checks.
- Provide role-based access to confidential records.
- Maintain audit logs for agent activities.
- Evaluate AI response accuracy and policy compliance.

## Technologies Used

- Python 3.12
- Groq API
- GPT-OSS-120B
- MySQL
- MySQL Workbench
- Streamlit
- Visual Studio Code
- CSV
- XML and ElementTree
- PBKDF2 password hashing

## Dataset

The project uses a fictional HR leave dataset containing
1,000 employee leave request records and 16 columns.

The dataset includes employee details, departments,
office locations, leave types, request dates, approval
status, recorded leave balances and manager remarks.

Dataset: HR_Leave_Requests_1000.csv

Policy Document: Leave_Policy_v1.0_Draft.docx

## Key Features

### Knowledge Agent

- Reads and extracts the HR policy document.
- Answers policy-related questions.
- Provides relevant policy clause references.
- Refers unsupported questions to HR.

### Autonomous Agent

- Understands employee questions.
- Automatically selects appropriate retrieval tools.
- Retrieves relevant information from MySQL.
- Performs preliminary leave eligibility checks.
- Generates context-aware responses.

### Authentication and Authorization

The application supports three user roles:

- Employee: Access to own records.
- Manager: Access to own and direct reports' records.
- HR: Access to registered employee records.

Passwords are securely hashed using PBKDF2-HMAC-SHA256.

### Conversational Memory

The agent maintains conversation context during the
authenticated session.

Persistent MySQL memory was implemented during development
but is disabled in the final authenticated interface
to reduce confidential information leakage risks.

### Observability and Audit Logging

The system records:

- AI model calls
- Tool execution
- Execution time
- Token usage
- Failed requests
- Denied tool access
- Estimated API costs when pricing is configured

### Agent Evaluation

The project includes 11 automated evaluation cases
covering policy accuracy, employee data retrieval,
access restrictions and prompt injection resistance.

Evaluation reports:

- evaluation_results.csv
- final_evaluation_results.csv

## System Architecture

User
  |
Streamlit Login Interface
  |
Authentication
  |
Groq AI Agent
  |
Role-Based Authorization
  |
Secure Tool Execution
  |
MySQL Database / Eligibility Engine
  |
AI Response

The agent also uses the HR policy document as its
knowledge source.

## Installation and Setup

### Step 1: Create a virtual environment

    py -3.12 -m venv .venv

### Step 2: Activate the virtual environment

    .\.venv\Scripts\Activate.ps1

### Step 3: Install dependencies

    python -m pip install -r requirements.txt

### Step 4: Configure MySQL

Create the hr_agent database and required tables using
the supplied SQL script.

Import HR_Leave_Requests_1000.csv into the leave_requests
table using MySQL Workbench.

Follow the database setup instructions in the SQL script.

### Step 5: Configure environment variables

Create a .env file using .env.example as a template.

Enter your MySQL credentials and Groq API key.

### Step 6: Create user accounts

    python create_users.py

Create passwords for the Employee, Manager and HR accounts.

### Step 7: Run the application

    python -m streamlit run app.py --server.address 127.0.0.1

Open the local Streamlit URL in your browser.

## Testing

The following scripts are available for testing:

- test_database.py
- test_groq.py
- test_hr_tools.py
- test_eligibility.py
- test_auth.py
- test_authorization.py
- test_secure_tools.py

Run the final authenticated evaluation using:

    python run_evals.py

## Project Limitations

- The HR policy is a draft document.
- The dataset contains fictional employee records.
- Recorded leave balances are historical snapshots.
- Public holidays are not included in eligibility calculations.
- HR access is limited to registered employee accounts.
- The agent cannot approve or reject leave requests.
- Final leave eligibility requires HR verification.
- AI-based evaluation does not guarantee complete accuracy.
- The application is a local academic prototype.

## Future Scope

- Advanced Retrieval-Augmented Generation (RAG)
- Vector database integration
- Real-time leave balance management
- Holiday calendar integration
- Human-in-the-loop approval workflows
- Enterprise authentication
- HR analytics dashboard
- Cloud deployment

## Conclusion

The HR Policy AI Agent demonstrates how autonomous agents
and knowledge agents can be combined with a relational
database to support HR operations.

The project integrates AI-powered policy assistance,
employee data retrieval, preliminary eligibility checks,
authentication, role-based access control and audit
logging within a single interactive application.

Developed as an academic AI Agents project.
