"""
Metrics Calculator Module
Calculates key performance indicators and metrics
"""
import pandas as pd
from datetime import datetime, timedelta


class MetricsCalculator:
    """Calculates training metrics and KPIs"""
    
    def __init__(self, db_connector):
        """
        Initialize MetricsCalculator
        
        Args:
            db_connector: DatabaseConnector instance
        """
        self.db = db_connector
    
    def calculate_overall_metrics(self):
        """Calculate overall training metrics"""
        query = """
        WITH overall_stats AS (
            SELECT 
                COUNT(DISTINCT e.employee_id) AS total_employees,
                COUNT(DISTINCT ta.assignment_id) AS total_assignments,
                COUNT(DISTINCT tc.completion_id) AS total_completions,
                COUNT(DISTINCT CASE WHEN course.is_mandatory = TRUE THEN ta.assignment_id END) AS mandatory_assignments,
                COUNT(DISTINCT CASE WHEN course.is_mandatory = TRUE THEN tc.completion_id END) AS mandatory_completions
            FROM employees e
            LEFT JOIN training_assignments ta ON e.employee_id = ta.employee_id
            LEFT JOIN training_courses course ON ta.course_id = course.course_id
            LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
            WHERE e.status = 'active'
        )
        SELECT 
            total_employees,
            total_assignments,
            total_completions,
            ROUND(
                total_completions::NUMERIC / NULLIF(total_assignments, 0) * 100, 2
            ) AS completion_rate,
            mandatory_assignments,
            mandatory_completions,
            ROUND(
                mandatory_completions::NUMERIC / NULLIF(mandatory_assignments, 0) * 100, 2
            ) AS compliance_rate
        FROM overall_stats
        """
        result = self.db.execute_query(query)
        if not result.empty:
            return result.iloc[0].to_dict()
        return {}
    
    def calculate_department_metrics(self):
        """Calculate metrics by department"""
        query = """
        SELECT 
            d.department_name,
            COUNT(DISTINCT e.employee_id) AS employee_count,
            COUNT(DISTINCT ta.assignment_id) AS total_assignments,
            COUNT(DISTINCT tc.completion_id) AS total_completions,
            ROUND(
                COUNT(DISTINCT tc.completion_id)::NUMERIC / 
                NULLIF(COUNT(DISTINCT ta.assignment_id), 0) * 100, 2
            ) AS completion_rate,
            ROUND(AVG(tc.score), 2) AS avg_score,
            ROUND(AVG(tc.time_spent_hours), 2) AS avg_hours_spent
        FROM departments d
        LEFT JOIN employees e ON d.department_id = e.department_id
        LEFT JOIN training_assignments ta ON e.employee_id = ta.employee_id
        LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
        WHERE e.status = 'active'
        GROUP BY d.department_id, d.department_name
        ORDER BY completion_rate DESC
        """
        return self.db.execute_query(query)
    
    def calculate_engagement_metrics(self):
        """Calculate employee engagement metrics"""
        query = """
        WITH monthly_activity AS (
            SELECT 
                DATE_TRUNC('month', tc.completion_date) AS month,
                COUNT(DISTINCT tc.employee_id) AS active_employees,
                COUNT(tc.completion_id) AS completions,
                AVG(tc.time_spent_hours) AS avg_time
            FROM training_completions tc
            WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '12 months'
            GROUP BY DATE_TRUNC('month', tc.completion_date)
        )
        SELECT 
            TO_CHAR(month, 'YYYY-MM') AS month,
            active_employees,
            completions,
            ROUND(avg_time::NUMERIC, 2) AS avg_hours,
            ROUND(completions::NUMERIC / NULLIF(active_employees, 0), 2) AS completions_per_employee
        FROM monthly_activity
        ORDER BY month
        """
        return self.db.execute_query(query)
    
    def calculate_course_effectiveness(self):
        """Calculate course effectiveness metrics"""
        query = """
        SELECT 
            c.course_name,
            c.duration_hours AS expected_hours,
            COUNT(tc.completion_id) AS completions,
            ROUND(AVG(tc.time_spent_hours), 2) AS avg_actual_hours,
            ROUND(AVG(tc.score), 2) AS avg_score,
            ROUND(STDDEV(tc.score), 2) AS score_std_dev,
            COUNT(CASE WHEN tc.completion_status = 'passed' THEN 1 END) AS passed,
            COUNT(CASE WHEN tc.completion_status = 'failed' THEN 1 END) AS failed,
            ROUND(
                COUNT(CASE WHEN tc.completion_status = 'passed' THEN 1 END)::NUMERIC /
                NULLIF(COUNT(tc.completion_id), 0) * 100, 2
            ) AS pass_rate
        FROM training_courses c
        LEFT JOIN training_completions tc ON c.course_id = tc.course_id
        GROUP BY c.course_id, c.course_name, c.duration_hours
        HAVING COUNT(tc.completion_id) > 0
        ORDER BY completions DESC
        """
        return self.db.execute_query(query)
    
    def calculate_compliance_by_department(self):
        """Calculate compliance metrics by department"""
        query = """
        SELECT 
            d.department_name,
            COUNT(DISTINCT e.employee_id) AS total_employees,
            COUNT(DISTINCT ta.assignment_id) FILTER (WHERE course.is_mandatory = TRUE) AS mandatory_assignments,
            COUNT(DISTINCT tc.completion_id) FILTER (WHERE course.is_mandatory = TRUE) AS mandatory_completed,
            ROUND(
                COUNT(DISTINCT tc.completion_id) FILTER (WHERE course.is_mandatory = TRUE)::NUMERIC /
                NULLIF(COUNT(DISTINCT ta.assignment_id) FILTER (WHERE course.is_mandatory = TRUE), 0) * 100, 2
            ) AS compliance_rate_percent,
            COUNT(DISTINCT CASE 
                WHEN ta.due_date < CURRENT_DATE AND tc.completion_id IS NULL AND course.is_mandatory = TRUE
                THEN ta.assignment_id 
            END) AS overdue_count
        FROM departments d
        JOIN employees e ON d.department_id = e.department_id
        LEFT JOIN training_assignments ta ON e.employee_id = ta.employee_id
        LEFT JOIN training_courses course ON ta.course_id = course.course_id
        LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
        WHERE e.status = 'active'
        GROUP BY d.department_id, d.department_name
        ORDER BY compliance_rate_percent DESC
        """
        return self.db.execute_query(query)
    
    def calculate_time_to_complete(self):
        """Calculate average time to complete trainings"""
        query = """
        SELECT 
            c.course_name,
            COUNT(tc.completion_id) AS total_completions,
            ROUND(AVG(tc.completion_date - ta.assigned_date), 1) AS avg_days_to_complete,
            MIN(tc.completion_date - ta.assigned_date) AS min_days,
            MAX(tc.completion_date - ta.assigned_date) AS max_days,
            PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY tc.completion_date - ta.assigned_date) AS median_days
        FROM training_completions tc
        JOIN training_assignments ta ON tc.assignment_id = ta.assignment_id
        JOIN training_courses c ON tc.course_id = c.course_id
        GROUP BY c.course_id, c.course_name
        ORDER BY avg_days_to_complete
        """
        return self.db.execute_query(query)
    
    def calculate_participation_rate(self, days=30):
        """
        Calculate employee participation rate over time period
        
        Args:
            days (int): Number of days to analyze
        """
        query = f"""
        WITH active_employees AS (
            SELECT COUNT(DISTINCT employee_id) AS total_active
            FROM employees
            WHERE status = 'active'
        ),
        participating_employees AS (
            SELECT COUNT(DISTINCT tc.employee_id) AS participated
            FROM training_completions tc
            WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '{days} days'
        )
        SELECT 
            ae.total_active,
            pe.participated,
            ROUND(pe.participated::NUMERIC / NULLIF(ae.total_active, 0) * 100, 2) AS participation_rate
        FROM active_employees ae, participating_employees pe
        """
        result = self.db.execute_query(query)
        if not result.empty:
            return result.iloc[0].to_dict()
        return {}
    
    def get_kpi_dashboard(self):
        """Get all key KPIs for dashboard"""
        overall = self.calculate_overall_metrics()
        participation = self.calculate_participation_rate()
        
        return {
            'overall_metrics': overall,
            'participation_30days': participation,
            'department_metrics': self.calculate_department_metrics().to_dict('records'),
            'engagement_metrics': self.calculate_engagement_metrics().to_dict('records')
        }
