"""
Training Analyzer Module
Analyzes training data and generates insights
"""
import os
import pandas as pd
from datetime import datetime, timedelta
from config import Config


class TrainingAnalyzer:
    """Analyzes employee training data"""
    
    def __init__(self, db_connector):
        """
        Initialize TrainingAnalyzer
        
        Args:
            db_connector: DatabaseConnector instance
        """
        self.db = db_connector
        self.sql_dir = Config.SQL_DIR
    
    def get_completion_summary(self):
        """Get overall training completion summary"""
        query = """
        SELECT 
            COUNT(DISTINCT ta.assignment_id) AS total_assignments,
            COUNT(DISTINCT tc.completion_id) AS completed_assignments,
            ROUND(
                COUNT(DISTINCT tc.completion_id)::NUMERIC / 
                NULLIF(COUNT(DISTINCT ta.assignment_id), 0) * 100, 2
            ) AS completion_rate_percent
        FROM training_assignments ta
        LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
        """
        return self.db.execute_query(query)
    
    def get_department_stats(self):
        """Get training statistics by department"""
        sql_file = os.path.join(self.sql_dir, 'training_completion.sql')
        
        # Execute query 2 from the file (Completion Rate by Department)
        query = """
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
        ORDER BY completion_rate_percent DESC
        """
        return self.db.execute_query(query)
    
    def get_course_performance(self):
        """Get training performance by course"""
        query = """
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
        ORDER BY completion_rate_percent DESC
        """
        return self.db.execute_query(query)
    
    def get_completion_trends(self, months=12):
        """
        Get monthly training completion trends
        
        Args:
            months (int): Number of months to analyze
        """
        query = f"""
        SELECT 
            TO_CHAR(tc.completion_date, 'YYYY-MM') AS month,
            COUNT(DISTINCT tc.completion_id) AS completions,
            COUNT(DISTINCT tc.employee_id) AS unique_employees,
            ROUND(AVG(tc.score), 2) AS avg_score
        FROM training_completions tc
        WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '{months} months'
        GROUP BY TO_CHAR(tc.completion_date, 'YYYY-MM')
        ORDER BY month
        """
        return self.db.execute_query(query)
    
    def get_employee_progress(self, employee_id=None):
        """
        Get individual employee training progress
        
        Args:
            employee_id (int): Employee ID (optional, returns all if None)
        """
        query = """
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
        """
        
        if employee_id:
            query += f" AND e.employee_id = {employee_id}"
        
        query += """
        GROUP BY e.employee_id, e.employee_name, d.department_name
        ORDER BY completion_rate_percent DESC
        """
        return self.db.execute_query(query)
    
    def get_compliance_summary(self):
        """Get compliance summary"""
        sql_file = os.path.join(self.sql_dir, 'compliance_report.sql')
        
        query = """
        SELECT 
            COUNT(DISTINCT e.employee_id) AS total_active_employees,
            COUNT(DISTINCT CASE 
                WHEN ta.assignment_id IS NOT NULL AND tc.completion_id IS NULL 
                AND tc_course.is_mandatory = TRUE 
                THEN e.employee_id 
            END) AS non_compliant_employees,
            ROUND(
                (COUNT(DISTINCT e.employee_id) - COUNT(DISTINCT CASE 
                    WHEN ta.assignment_id IS NOT NULL AND tc.completion_id IS NULL 
                    AND tc_course.is_mandatory = TRUE 
                    THEN e.employee_id 
                END))::NUMERIC / NULLIF(COUNT(DISTINCT e.employee_id), 0) * 100, 2
            ) AS compliance_rate_percent
        FROM employees e
        LEFT JOIN training_assignments ta ON e.employee_id = ta.employee_id
        LEFT JOIN training_courses tc_course ON ta.course_id = tc_course.course_id
        LEFT JOIN training_completions tc ON ta.assignment_id = tc.assignment_id
        WHERE e.status = 'active'
        """
        return self.db.execute_query(query)
    
    def get_overdue_trainings(self):
        """Get list of overdue mandatory trainings"""
        query = """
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
        ORDER BY days_overdue DESC, e.employee_name
        """
        return self.db.execute_query(query)
    
    def get_top_performers(self, limit=10, days=90):
        """
        Get top performing employees
        
        Args:
            limit (int): Number of top performers to return
            days (int): Time period in days
        """
        query = f"""
        SELECT 
            e.employee_name,
            d.department_name,
            COUNT(tc.completion_id) AS trainings_completed,
            ROUND(AVG(tc.score), 2) AS avg_score,
            ROUND(AVG(tc.time_spent_hours), 2) AS avg_hours_spent
        FROM training_completions tc
        JOIN employees e ON tc.employee_id = e.employee_id
        LEFT JOIN departments d ON e.department_id = d.department_id
        WHERE tc.completion_date >= CURRENT_DATE - INTERVAL '{days} days'
        GROUP BY e.employee_id, e.employee_name, d.department_name
        HAVING COUNT(tc.completion_id) > 0
        ORDER BY trainings_completed DESC, avg_score DESC
        LIMIT {limit}
        """
        return self.db.execute_query(query)
