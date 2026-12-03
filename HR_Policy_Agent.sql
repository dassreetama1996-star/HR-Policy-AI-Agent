CREATE DATABASE hr_agent;
USE hr_agent;
USE hr_agent;

CREATE TABLE leave_requests (
    request_id VARCHAR(10) PRIMARY KEY,
    employee_id VARCHAR(10),
    employee_name VARCHAR(100),
    department VARCHAR(100),
    office_location VARCHAR(50),
    leave_type VARCHAR(50),
    request_date VARCHAR(20),
    start_date VARCHAR(20),
    end_date VARCHAR(20),
    leave_days INT,
    reason VARCHAR(255),
    status VARCHAR(20),
    balance_before INT,
    balance_after INT,
    decision_date VARCHAR(20),
    manager_remark VARCHAR(255)
);
DESCRIBE leave_requests;
SET SQL_SAFE_UPDATES = 0;

UPDATE leave_requests
SET decision_date = NULL
WHERE TRIM(decision_date) = '';
ALTER TABLE leave_requests
MODIFY COLUMN request_date DATE,
MODIFY COLUMN start_date DATE,
MODIFY COLUMN end_date DATE,
MODIFY COLUMN decision_date DATE;

SET SQL_SAFE_UPDATES = 1;
DESCRIBE leave_requests;

ALTER TABLE leave_requests
MODIFY COLUMN request_date DATE,
MODIFY COLUMN start_date DATE,
MODIFY COLUMN end_date DATE,
MODIFY COLUMN decision_date DATE;
DESCRIBE leave_requests;
SELECT COUNT(*) FROM leave_requests;
SHOW VARIABLES LIKE 'port';