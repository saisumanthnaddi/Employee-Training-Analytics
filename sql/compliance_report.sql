-- Compliance Reporting Queries
-- Tracks mandatory training compliance and identifies non-compliant employees

-- 1. Overall Compliance Summary
SELECT 
    COUNT(DISTINCT e.employee_id) AS total_active_employees,
    COUNT(DISTINCT CASE 
        WHEN ta.assignment_id IS NOT NULL AND tc.completion_id IS NULL 
        AND ta.is_mandatory = TRUE 
        THEN e.employee_id 
    END) AS non_compliant_employees,
    ROUND(
        (COUNT(DISTINCT e.employee_id) - COUNT(DISTINCT CASE 
            WHEN ta.assignment_id IS NOT NULL AND tc.completion_id IS NULL 
            AND ta.is_mandatory = TRUE 
            THEN e.employee_id 
        END))::NUMERIC / NULLIF(COUNT(DISTINCT e.employee_id), 0) * 100, 2
    ) AS compliance_rate_percent
FROM employees e
LEFT JOIN training_assignments ta ON e.employee_id = ta.employee_id
LEFT JOIN training_courses course ON ta.course_id = course.course_id
LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
WHERE e.status = 'active';

-- 2. Compliance Rate by Department
SELECT 
    d.department_name,
    COUNT(DISTINCT e.employee_id) AS total_employees,
    COUNT(DISTINCT ta.assignment_id) FILTER (WHERE course.is_mandatory = TRUE) AS mandatory_assignments,
    COUNT(DISTINCT tc.completion_id) FILTER (WHERE course.is_mandatory = TRUE) AS mandatory_completed,
    ROUND(
        COUNT(DISTINCT tc.completion_id) FILTER (WHERE course.is_mandatory = TRUE)::NUMERIC /
        NULLIF(COUNT(DISTINCT ta.assignment_id) FILTER (WHERE course.is_mandatory = TRUE), 0) * 100, 2
    ) AS compliance_rate_percent
FROM departments d
JOIN employees e ON d.department_id = e.department_id
LEFT JOIN training_assignments ta ON e.employee_id = ta.employee_id
LEFT JOIN training_courses course ON ta.course_id = course.course_id
LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
WHERE e.status = 'active'
GROUP BY d.department_id, d.department_name
ORDER BY compliance_rate_percent DESC;

-- 3. Non-Compliant Employees List
SELECT 
    e.employee_id,
    e.employee_name,
    e.email,
    d.department_name,
    e.job_title,
    course.course_name AS missing_course,
    ta.assigned_date,
    ta.due_date,
    CASE 
        WHEN ta.due_date < CURRENT_DATE THEN 'Overdue'
        WHEN ta.due_date BETWEEN CURRENT_DATE AND CURRENT_DATE + INTERVAL '30 days' THEN 'Due Soon'
        ELSE 'Upcoming'
    END AS urgency,
    CURRENT_DATE - ta.due_date AS days_overdue
FROM employees e
JOIN training_assignments ta ON e.employee_id = ta.employee_id
JOIN training_courses course ON ta.course_id = course.course_id
LEFT JOIN departments d ON e.department_id = d.department_id
LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
WHERE e.status = 'active'
    AND course.is_mandatory = TRUE
    AND tc.completion_id IS NULL
ORDER BY ta.due_date, e.employee_name;

-- 4. Overdue Mandatory Trainings
SELECT 
    e.employee_id,
    e.employee_name,
    e.email,
    d.department_name,
    course.course_name,
    ta.assigned_date,
    ta.due_date,
    CURRENT_DATE - ta.due_date AS days_overdue,
    CASE 
        WHEN CURRENT_DATE - ta.due_date > 90 THEN 'Critical'
        WHEN CURRENT_DATE - ta.due_date > 30 THEN 'High'
        ELSE 'Medium'
    END AS priority
FROM employees e
JOIN training_assignments ta ON e.employee_id = ta.employee_id
JOIN training_courses course ON ta.course_id = course.course_id
LEFT JOIN departments d ON e.department_id = d.department_id
LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
WHERE e.status = 'active'
    AND course.is_mandatory = TRUE
    AND tc.completion_id IS NULL
    AND ta.due_date < CURRENT_DATE
ORDER BY days_overdue DESC, e.employee_name;

-- 5. Compliance by Mandatory Course
SELECT 
    course.course_name,
    COUNT(DISTINCT ta.assignment_id) AS total_assigned,
    COUNT(DISTINCT tc.completion_id) AS completed,
    COUNT(DISTINCT ta.assignment_id) - COUNT(DISTINCT tc.completion_id) AS pending,
    COUNT(DISTINCT CASE 
        WHEN ta.due_date < CURRENT_DATE AND tc.completion_id IS NULL 
        THEN ta.assignment_id 
    END) AS overdue,
    ROUND(
        COUNT(DISTINCT tc.completion_id)::NUMERIC /
        NULLIF(COUNT(DISTINCT ta.assignment_id), 0) * 100, 2
    ) AS compliance_rate_percent
FROM training_courses course
LEFT JOIN training_assignments ta ON course.course_id = ta.course_id
LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
WHERE course.is_mandatory = TRUE
GROUP BY course.course_id, course.course_name
ORDER BY compliance_rate_percent ASC;

-- 6. Employees with Perfect Compliance
SELECT 
    e.employee_id,
    e.employee_name,
    d.department_name,
    e.hire_date,
    COUNT(DISTINCT ta.assignment_id) FILTER (WHERE course.is_mandatory = TRUE) AS mandatory_assigned,
    COUNT(DISTINCT tc.completion_id) FILTER (WHERE course.is_mandatory = TRUE) AS mandatory_completed,
    ROUND(AVG(tc.score) FILTER (WHERE course.is_mandatory = TRUE), 2) AS avg_compliance_score
FROM employees e
LEFT JOIN departments d ON e.department_id = d.department_id
LEFT JOIN training_assignments ta ON e.employee_id = ta.employee_id
LEFT JOIN training_courses course ON ta.course_id = course.course_id
LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
WHERE e.status = 'active'
GROUP BY e.employee_id, e.employee_name, d.department_name, e.hire_date
HAVING COUNT(DISTINCT ta.assignment_id) FILTER (WHERE course.is_mandatory = TRUE) > 0
    AND COUNT(DISTINCT ta.assignment_id) FILTER (WHERE course.is_mandatory = TRUE) = 
        COUNT(DISTINCT tc.completion_id) FILTER (WHERE course.is_mandatory = TRUE)
ORDER BY mandatory_completed DESC, avg_compliance_score DESC;

-- 7. Upcoming Compliance Deadlines (Next 60 Days)
SELECT 
    course.course_name,
    COUNT(DISTINCT ta.assignment_id) AS assignments_due,
    ta.due_date,
    CURRENT_DATE + INTERVAL '1 day' AS days_remaining,
    ta.due_date - CURRENT_DATE AS days_until_due,
    STRING_AGG(DISTINCT d.department_name, ', ') AS affected_departments
FROM training_assignments ta
JOIN training_courses course ON ta.course_id = course.course_id
JOIN employees e ON ta.employee_id = e.employee_id
LEFT JOIN departments d ON e.department_id = d.department_id
LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
WHERE course.is_mandatory = TRUE
    AND tc.completion_id IS NULL
    AND ta.due_date BETWEEN CURRENT_DATE AND CURRENT_DATE + INTERVAL '60 days'
    AND e.status = 'active'
GROUP BY course.course_id, course.course_name, ta.due_date
ORDER BY ta.due_date;

-- 8. Department Compliance Scorecard
SELECT 
    d.department_name,
    COUNT(DISTINCT e.employee_id) AS total_employees,
    COUNT(DISTINCT ta.assignment_id) FILTER (WHERE course.is_mandatory = true) AS mandatory_trainings,
    COUNT(DISTINCT tc.completion_id) FILTER (WHERE course.is_mandatory = true) AS completed_mandatory,
    COUNT(DISTINCT ta.assignment_id) FILTER (
        WHERE course.is_mandatory = true 
        AND tc.completion_id IS NULL 
        AND ta.due_date < CURRENT_DATE
    ) AS overdue_mandatory,
    ROUND(
        COUNT(DISTINCT tc.completion_id) FILTER (WHERE course.is_mandatory = true)::NUMERIC /
        NULLIF(COUNT(DISTINCT ta.assignment_id) FILTER (WHERE course.is_mandatory = true), 0) * 100, 2
    ) AS compliance_score,
    CASE 
        WHEN ROUND(
            COUNT(DISTINCT tc.completion_id) FILTER (WHERE course.is_mandatory = true)::NUMERIC /
            NULLIF(COUNT(DISTINCT ta.assignment_id) FILTER (WHERE course.is_mandatory = true), 0) * 100, 2
        ) >= 95 THEN 'Excellent'
        WHEN ROUND(
            COUNT(DISTINCT tc.completion_id) FILTER (WHERE course.is_mandatory = true)::NUMERIC /
            NULLIF(COUNT(DISTINCT ta.assignment_id) FILTER (WHERE course.is_mandatory = true), 0) * 100, 2
        ) >= 80 THEN 'Good'
        WHEN ROUND(
            COUNT(DISTINCT tc.completion_id) FILTER (WHERE course.is_mandatory = true)::NUMERIC /
            NULLIF(COUNT(DISTINCT ta.assignment_id) FILTER (WHERE course.is_mandatory = true), 0) * 100, 2
        ) >= 60 THEN 'Needs Improvement'
        ELSE 'Critical'
    END AS compliance_grade
FROM departments d
JOIN employees e ON d.department_id = e.department_id
LEFT JOIN training_assignments ta ON e.employee_id = ta.employee_id
LEFT JOIN training_courses course ON ta.course_id = course.course_id
LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
WHERE e.status = 'active'
GROUP BY d.department_id, d.department_name
ORDER BY compliance_score DESC;
