-- Employee Engagement Metrics Queries
-- Analyzes employee participation, activity levels, and training engagement

-- 1. Monthly Engagement Trends
SELECT 
    TO_CHAR(tc.completion_date, 'YYYY-MM') AS month,
    COUNT(DISTINCT tc.employee_id) AS active_employees,
    COUNT(tc.completion_id) AS total_completions,
    ROUND(AVG(tc.time_spent_hours), 2) AS avg_hours_spent,
    ROUND(AVG(tc.score), 2) AS avg_score,
    ROUND(
        COUNT(tc.completion_id)::NUMERIC / 
        NULLIF(COUNT(DISTINCT tc.employee_id), 0), 2
    ) AS completions_per_employee
FROM training_completions tc
WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '12 months'
GROUP BY TO_CHAR(tc.completion_date, 'YYYY-MM')
ORDER BY month;

-- 2. Employee Participation Rate
WITH active_employees AS (
    SELECT COUNT(DISTINCT employee_id) AS total_active
    FROM employees
    WHERE status = 'active'
),
participating_employees AS (
    SELECT 
        DATE_TRUNC('month', tc.completion_date) AS month,
        COUNT(DISTINCT tc.employee_id) AS participated
    FROM training_completions tc
    WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '6 months'
    GROUP BY DATE_TRUNC('month', tc.completion_date)
)
SELECT 
    TO_CHAR(pe.month, 'YYYY-MM') AS month,
    ae.total_active,
    pe.participated,
    ROUND(pe.participated::NUMERIC / NULLIF(ae.total_active, 0) * 100, 2) AS participation_rate_percent
FROM participating_employees pe
CROSS JOIN active_employees ae
ORDER BY pe.month;

-- 3. Course Engagement Analysis
SELECT 
    c.course_name,
    c.is_mandatory,
    COUNT(DISTINCT tc.employee_id) AS unique_learners,
    COUNT(tc.completion_id) AS total_completions,
    ROUND(AVG(tc.time_spent_hours), 2) AS avg_hours_spent,
    ROUND(AVG(tc.score), 2) AS avg_score,
    ROUND(STDDEV(tc.score), 2) AS score_std_dev,
    MIN(tc.score) AS min_score,
    MAX(tc.score) AS max_score,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY tc.score) AS median_score
FROM training_courses c
LEFT JOIN training_completions tc ON c.course_id = tc.course_id
WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '6 months'
GROUP BY c.course_id, c.course_name, c.is_mandatory
HAVING COUNT(tc.completion_id) > 0
ORDER BY unique_learners DESC;

-- 4. Employee Engagement Levels
WITH employee_activity AS (
    SELECT 
        e.employee_id,
        e.employee_name,
        d.department_name,
        COUNT(tc.completion_id) AS completions_last_90_days,
        ROUND(AVG(tc.score), 2) AS avg_score,
        MAX(tc.completion_date) AS last_completion_date,
        CURRENT_DATE - MAX(tc.completion_date) AS days_since_last_training
    FROM employees e
    LEFT JOIN departments d ON e.department_id = d.department_id
    LEFT JOIN training_completions tc ON e.employee_id = tc.employee_id 
        AND tc.completion_date >= CURRENT_DATE - INTERVAL '90 days'
    WHERE e.status = 'active'
    GROUP BY e.employee_id, e.employee_name, d.department_name
)
SELECT 
    employee_name,
    department_name,
    completions_last_90_days,
    avg_score,
    last_completion_date,
    days_since_last_training,
    CASE 
        WHEN completions_last_90_days >= 5 THEN 'Highly Engaged'
        WHEN completions_last_90_days >= 2 THEN 'Moderately Engaged'
        WHEN completions_last_90_days >= 1 THEN 'Low Engagement'
        ELSE 'Inactive'
    END AS engagement_level
FROM employee_activity
ORDER BY completions_last_90_days DESC, avg_score DESC;

-- 5. Department Engagement Comparison
SELECT 
    d.department_name,
    COUNT(DISTINCT e.employee_id) AS total_employees,
    COUNT(DISTINCT tc.employee_id) FILTER (
        WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '30 days'
    ) AS active_learners_30days,
    COUNT(tc.completion_id) FILTER (
        WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '30 days'
    ) AS completions_30days,
    ROUND(
        COUNT(DISTINCT tc.employee_id) FILTER (
            WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '30 days'
        )::NUMERIC / NULLIF(COUNT(DISTINCT e.employee_id), 0) * 100, 2
    ) AS engagement_rate_percent,
    ROUND(
        COUNT(tc.completion_id) FILTER (
            WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '30 days'
        )::NUMERIC / NULLIF(COUNT(DISTINCT e.employee_id), 0), 2
    ) AS avg_completions_per_employee
FROM departments d
JOIN employees e ON d.department_id = e.department_id
LEFT JOIN training_completions tc ON e.employee_id = tc.employee_id
WHERE e.status = 'active'
GROUP BY d.department_id, d.department_name
ORDER BY engagement_rate_percent DESC;

-- 6. Training Velocity (Average time between completions)
WITH employee_completions AS (
    SELECT 
        employee_id,
        completion_date,
        LAG(completion_date) OVER (PARTITION BY employee_id ORDER BY completion_date) AS prev_completion_date
    FROM training_completions
    WHERE completion_date >= CURRENT_DATE - INTERVAL '6 months'
)
SELECT 
    e.employee_name,
    d.department_name,
    COUNT(ec.completion_date) AS total_completions,
    ROUND(AVG(ec.completion_date - ec.prev_completion_date), 1) AS avg_days_between_trainings,
    MIN(ec.completion_date - ec.prev_completion_date) AS min_days_between,
    MAX(ec.completion_date - ec.prev_completion_date) AS max_days_between
FROM employee_completions ec
JOIN employees e ON ec.employee_id = e.employee_id
LEFT JOIN departments d ON e.department_id = d.department_id
WHERE ec.prev_completion_date IS NOT NULL
GROUP BY e.employee_id, e.employee_name, d.department_name
HAVING COUNT(ec.completion_date) >= 2
ORDER BY avg_days_between_trainings;

-- 7. Peak Training Activity Times
SELECT 
    EXTRACT(DOW FROM tc.completion_date) AS day_of_week,
    CASE EXTRACT(DOW FROM tc.completion_date)
        WHEN 0 THEN 'Sunday'
        WHEN 1 THEN 'Monday'
        WHEN 2 THEN 'Tuesday'
        WHEN 3 THEN 'Wednesday'
        WHEN 4 THEN 'Thursday'
        WHEN 5 THEN 'Friday'
        WHEN 6 THEN 'Saturday'
    END AS day_name,
    COUNT(tc.completion_id) AS total_completions,
    COUNT(DISTINCT tc.employee_id) AS unique_employees,
    ROUND(AVG(tc.time_spent_hours), 2) AS avg_hours_spent
FROM training_completions tc
WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '3 months'
GROUP BY EXTRACT(DOW FROM tc.completion_date)
ORDER BY day_of_week;

-- 8. Repeat Learners Analysis
SELECT 
    e.employee_name,
    d.department_name,
    COUNT(DISTINCT tc.course_id) AS unique_courses_taken,
    COUNT(tc.completion_id) AS total_completions,
    ROUND(AVG(tc.score), 2) AS avg_score,
    MIN(tc.completion_date) AS first_training,
    MAX(tc.completion_date) AS latest_training,
    MAX(tc.completion_date) - MIN(tc.completion_date) AS training_span_days
FROM employees e
JOIN training_completions tc ON e.employee_id = tc.employee_id
LEFT JOIN departments d ON e.department_id = d.department_id
WHERE e.status = 'active'
GROUP BY e.employee_id, e.employee_name, d.department_name
HAVING COUNT(tc.completion_id) >= 3
ORDER BY total_completions DESC, avg_score DESC;

-- 9. Training Completion Success Rate by Employee Tenure
SELECT 
    CASE 
        WHEN EXTRACT(YEAR FROM AGE(CURRENT_DATE, e.hire_date)) < 1 THEN '0-1 years'
        WHEN EXTRACT(YEAR FROM AGE(CURRENT_DATE, e.hire_date)) < 3 THEN '1-3 years'
        WHEN EXTRACT(YEAR FROM AGE(CURRENT_DATE, e.hire_date)) < 5 THEN '3-5 years'
        ELSE '5+ years'
    END AS tenure_group,
    COUNT(DISTINCT e.employee_id) AS employees,
    COUNT(tc.completion_id) AS total_completions,
    ROUND(AVG(tc.score), 2) AS avg_score,
    COUNT(CASE WHEN tc.completion_status = 'passed' THEN 1 END) AS passed,
    COUNT(CASE WHEN tc.completion_status = 'failed' THEN 1 END) AS failed,
    ROUND(
        COUNT(CASE WHEN tc.completion_status = 'passed' THEN 1 END)::NUMERIC /
        NULLIF(COUNT(tc.completion_id), 0) * 100, 2
    ) AS success_rate_percent
FROM employees e
LEFT JOIN training_completions tc ON e.employee_id = tc.employee_id
WHERE e.status = 'active' AND e.hire_date IS NOT NULL
GROUP BY tenure_group
ORDER BY 
    CASE tenure_group
        WHEN '0-1 years' THEN 1
        WHEN '1-3 years' THEN 2
        WHEN '3-5 years' THEN 3
        ELSE 4
    END;

-- 10. Manager/Team Leader Training Activity
-- (Assumes employees with 'Manager' or 'Lead' in job title)
SELECT 
    e.employee_name,
    e.job_title,
    d.department_name,
    COUNT(tc.completion_id) AS completions_last_quarter,
    ROUND(AVG(tc.score), 2) AS avg_score,
    MAX(tc.completion_date) AS last_training_date,
    COUNT(DISTINCT tc.course_id) AS unique_courses
FROM employees e
LEFT JOIN departments d ON e.department_id = d.department_id
LEFT JOIN training_completions tc ON e.employee_id = tc.employee_id 
    AND tc.completion_date >= CURRENT_DATE - INTERVAL '90 days'
WHERE e.status = 'active'
    AND (e.job_title ILIKE '%Manager%' OR e.job_title ILIKE '%Lead%' OR e.job_title ILIKE '%Director%')
GROUP BY e.employee_id, e.employee_name, e.job_title, d.department_name
ORDER BY completions_last_quarter DESC;
