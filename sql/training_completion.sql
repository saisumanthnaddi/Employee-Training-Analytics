-- Training Completion Analysis Queries
-- Provides comprehensive analysis of training completion rates and trends

-- 1. Overall Completion Rate
SELECT 
    COUNT(DISTINCT ta.assignment_id) AS total_assignments,
    COUNT(DISTINCT tc.completion_id) AS completed_assignments,
    ROUND(
        COUNT(DISTINCT tc.completion_id)::NUMERIC / 
        NULLIF(COUNT(DISTINCT ta.assignment_id), 0) * 100, 2
    ) AS completion_rate_percent
FROM training_assignments ta
LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id;

-- 2. Completion Rate by Department
SELECT 
    d.department_name,
    COUNT(DISTINCT ta.assignment_id) AS total_assignments,
    COUNT(DISTINCT tc.completion_id) AS completed_assignments,
    ROUND(
        COUNT(DISTINCT tc.completion_id)::NUMERIC / 
        NULLIF(COUNT(DISTINCT ta.assignment_id), 0) * 100, 2
    ) AS completion_rate_percent
FROM training_assignments ta
JOIN employees e ON ta.employee_id = e.employee_id
JOIN departments d ON e.department_id = d.department_id
LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
GROUP BY d.department_name
ORDER BY completion_rate_percent DESC;

-- 3. Completion Rate by Course
SELECT 
    c.course_name,
    c.is_mandatory,
    COUNT(DISTINCT ta.assignment_id) AS total_assignments,
    COUNT(DISTINCT tc.completion_id) AS completed_assignments,
    ROUND(
        COUNT(DISTINCT tc.completion_id)::NUMERIC / 
        NULLIF(COUNT(DISTINCT ta.assignment_id), 0) * 100, 2
    ) AS completion_rate_percent,
    ROUND(AVG(tc.time_spent_hours), 2) AS avg_time_spent_hours,
    ROUND(AVG(tc.score), 2) AS avg_score
FROM training_courses c
LEFT JOIN training_assignments ta ON c.course_id = ta.course_id
LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
GROUP BY c.course_id, c.course_name, c.is_mandatory
ORDER BY completion_rate_percent DESC;

-- 4. Monthly Completion Trends (Last 12 Months)
SELECT 
    TO_CHAR(tc.completion_date, 'YYYY-MM') AS month,
    COUNT(DISTINCT tc.completion_id) AS completions,
    COUNT(DISTINCT tc.employee_id) AS unique_employees,
    ROUND(AVG(tc.score), 2) AS avg_score
FROM training_completions tc
WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '12 months'
GROUP BY TO_CHAR(tc.completion_date, 'YYYY-MM')
ORDER BY month;

-- 5. Employee Training Progress
SELECT 
    e.employee_id,
    e.employee_name,
    d.department_name,
    COUNT(DISTINCT ta.assignment_id) AS total_assigned,
    COUNT(DISTINCT tc.completion_id) AS completed,
    COUNT(DISTINCT ta.assignment_id) - COUNT(DISTINCT tc.completion_id) AS pending,
    ROUND(
        COUNT(DISTINCT tc.completion_id)::NUMERIC / 
        NULLIF(COUNT(DISTINCT ta.assignment_id), 0) * 100, 2
    ) AS completion_rate_percent
FROM employees e
LEFT JOIN departments d ON e.department_id = d.department_id
LEFT JOIN training_assignments ta ON e.employee_id = ta.employee_id
LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
WHERE e.status = 'active'
GROUP BY e.employee_id, e.employee_name, d.department_name
ORDER BY completion_rate_percent DESC;

-- 6. Average Time to Complete Training
SELECT 
    c.course_name,
    COUNT(tc.completion_id) AS total_completions,
    ROUND(AVG(tc.completion_date - ta.assigned_date), 1) AS avg_days_to_complete,
    ROUND(AVG(tc.time_spent_hours), 2) AS avg_hours_spent,
    MIN(tc.completion_date - ta.assigned_date) AS min_days,
    MAX(tc.completion_date - ta.assigned_date) AS max_days
FROM training_completions tc
JOIN training_assignments ta ON tc.assignment_id = ta.assignment_id
JOIN training_courses c ON tc.course_id = c.course_id
GROUP BY c.course_id, c.course_name
ORDER BY avg_days_to_complete;

-- 7. Top Performing Employees (Last Quarter)
SELECT 
    e.employee_name,
    d.department_name,
    COUNT(tc.completion_id) AS trainings_completed,
    ROUND(AVG(tc.score), 2) AS avg_score,
    ROUND(AVG(tc.time_spent_hours), 2) AS avg_hours_spent
FROM training_completions tc
JOIN employees e ON tc.employee_id = e.employee_id
LEFT JOIN departments d ON e.department_id = d.department_id
WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '3 months'
GROUP BY e.employee_id, e.employee_name, d.department_name
HAVING COUNT(tc.completion_id) >= 3
ORDER BY trainings_completed DESC, avg_score DESC
LIMIT 20;

-- 8. Training Completion Status Summary
SELECT 
    ta.status,
    COUNT(*) AS count,
    ROUND(COUNT(*)::NUMERIC / SUM(COUNT(*)) OVER () * 100, 2) AS percentage
FROM training_assignments ta
GROUP BY ta.status
ORDER BY count DESC;
