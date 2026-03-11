-- Database Schema for Employee Training Analytics
-- This schema supports tracking employee training assignments, completions, and compliance

-- Departments table
CREATE TABLE IF NOT EXISTS departments (
    department_id SERIAL PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL,
    department_head VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Employees table
CREATE TABLE IF NOT EXISTS employees (
    employee_id SERIAL PRIMARY KEY,
    employee_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    department_id INTEGER REFERENCES departments(department_id),
    job_title VARCHAR(100),
    hire_date DATE,
    status VARCHAR(20) DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Training courses table
CREATE TABLE IF NOT EXISTS training_courses (
    course_id SERIAL PRIMARY KEY,
    course_name VARCHAR(200) NOT NULL,
    course_description TEXT,
    duration_hours DECIMAL(5,2),
    is_mandatory BOOLEAN DEFAULT FALSE,
    compliance_period_days INTEGER,  -- Days within which course must be completed
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Training assignments table
CREATE TABLE IF NOT EXISTS training_assignments (
    assignment_id SERIAL PRIMARY KEY,
    employee_id INTEGER REFERENCES employees(employee_id),
    course_id INTEGER REFERENCES training_courses(course_id),
    assigned_date DATE NOT NULL,
    due_date DATE,
    assigned_by VARCHAR(100),
    status VARCHAR(20) DEFAULT 'pending',  -- pending, in_progress, completed, overdue
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Training completions table
CREATE TABLE IF NOT EXISTS training_completions (
    completion_id SERIAL PRIMARY KEY,
    assignment_id INTEGER REFERENCES training_assignments(assignment_id),
    employee_id INTEGER REFERENCES employees(employee_id),
    course_id INTEGER REFERENCES training_courses(course_id),
    completion_date DATE NOT NULL,
    score DECIMAL(5,2),  -- Optional: test/assessment score
    time_spent_hours DECIMAL(5,2),
    completion_status VARCHAR(20) DEFAULT 'passed',  -- passed, failed, incomplete
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for better query performance
CREATE INDEX idx_employees_department ON employees(department_id);
CREATE INDEX idx_assignments_employee ON training_assignments(employee_id);
CREATE INDEX idx_assignments_course ON training_assignments(course_id);
CREATE INDEX idx_assignments_status ON training_assignments(status);
CREATE INDEX idx_completions_employee ON training_completions(employee_id);
CREATE INDEX idx_completions_course ON training_completions(course_id);
CREATE INDEX idx_completions_date ON training_completions(completion_date);

-- Create views for common queries

-- Active employees with department information
CREATE OR REPLACE VIEW v_active_employees AS
SELECT 
    e.employee_id,
    e.employee_name,
    e.email,
    e.job_title,
    e.hire_date,
    d.department_id,
    d.department_name
FROM employees e
LEFT JOIN departments d ON e.department_id = d.department_id
WHERE e.status = 'active';

-- Training assignments with course details
CREATE OR REPLACE VIEW v_training_assignments_detail AS
SELECT 
    ta.assignment_id,
    ta.employee_id,
    e.employee_name,
    e.email,
    d.department_name,
    ta.course_id,
    tc.course_name,
    tc.is_mandatory,
    ta.assigned_date,
    ta.due_date,
    ta.status,
    CASE 
        WHEN ta.due_date < CURRENT_DATE AND ta.status != 'completed' THEN TRUE
        ELSE FALSE
    END AS is_overdue
FROM training_assignments ta
JOIN employees e ON ta.employee_id = e.employee_id
JOIN training_courses tc ON ta.course_id = tc.course_id
LEFT JOIN departments d ON e.department_id = d.department_id;
