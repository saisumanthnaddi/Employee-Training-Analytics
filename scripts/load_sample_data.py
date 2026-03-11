"""
Sample Data Loader Script
Loads sample training data into the database for testing
"""
import os
import sys
import pandas as pd
from datetime import datetime, timedelta
import random

# Add parent directory to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import Config
from src.database.db_connector import DatabaseConnector


def generate_sample_data():
    """Generate comprehensive sample training data"""
    
    # Departments
    departments = [
        ('Engineering', 'Alice Williams'),
        ('Human Resources', 'Bob Thompson'),
        ('Sales', 'Carol Martinez'),
        ('Marketing', 'David Johnson'),
        ('Finance', 'Eva Rodriguez')
    ]
    
    # Training Courses
    courses = [
        ('Workplace Safety', 'Essential workplace safety training', 2.0, True, 365),
        ('Code of Conduct', 'Company code of conduct and ethics', 1.5, True, 365),
        ('Data Privacy & Security', 'GDPR and data protection training', 3.0, True, 365),
        ('Python Programming', 'Introduction to Python programming', 20.0, False, None),
        ('Leadership Skills', 'Developing leadership capabilities', 15.0, False, None),
        ('Communication Skills', 'Effective workplace communication', 8.0, False, None),
        ('Project Management', 'Agile project management fundamentals', 12.0, False, None),
        ('Excel Advanced', 'Advanced Excel analytics and reporting', 10.0, False, None),
        ('Customer Service Excellence', 'Best practices in customer service', 6.0, False, None),
        ('Time Management', 'Productivity and time management', 4.0, False, None)
    ]
    
    # Employees
    employees = [
        ('John Smith', 'john.smith@company.com', 1, 'Software Engineer', '2020-03-15'),
        ('Sarah Johnson', 'sarah.johnson@company.com', 2, 'HR Manager', '2019-07-01'),
        ('Michael Chen', 'michael.chen@company.com', 1, 'Senior Developer', '2018-11-20'),
        ('Emily Davis', 'emily.davis@company.com', 3, 'Sales Representative', '2021-02-10'),
        ('Robert Wilson', 'robert.wilson@company.com', 4, 'Marketing Specialist', '2020-09-05'),
        ('Jennifer Brown', 'jennifer.brown@company.com', 1, 'DevOps Engineer', '2019-04-12'),
        ('David Lee', 'david.lee@company.com', 5, 'Financial Analyst', '2021-06-18'),
        ('Lisa Anderson', 'lisa.anderson@company.com', 2, 'Recruiter', '2020-01-22'),
        ('James Taylor', 'james.taylor@company.com', 3, 'Account Manager', '2019-10-08'),
        ('Maria Garcia', 'maria.garcia@company.com', 1, 'QA Engineer', '2021-03-30'),
        ('Christopher Martinez', 'chris.martinez@company.com', 4, 'Content Manager', '2020-08-14'),
        ('Amanda White', 'amanda.white@company.com', 5, 'Senior Accountant', '2018-05-25'),
        ('Daniel Thomas', 'daniel.thomas@company.com', 1, 'Tech Lead', '2017-09-12'),
        ('Jessica Moore', 'jessica.moore@company.com', 3, 'Sales Director', '2016-11-03'),
        ('Matthew Jackson', 'matthew.jackson@company.com', 2, 'HR Coordinator', '2021-04-07')
    ]
    
    return departments, courses, employees


def load_sample_data():
    """Load sample data into database"""
    
    print("Connecting to database...")
    db = DatabaseConnector()
    
    if not db.test_connection():
        print("Failed to connect to database!")
        return
    
    print("Generating sample data...")
    departments, courses, employees = generate_sample_data()
    
    try:
        # Insert Departments
        print("\nInserting departments...")
        for dept_name, dept_head in departments:
            query = """
            INSERT INTO departments (department_name, department_head)
            VALUES (:name, :head)
            ON CONFLICT DO NOTHING
            """
            db.execute_non_query(query, {'name': dept_name, 'head': dept_head})
        print(f"Inserted {len(departments)} departments")
        
        # Insert Courses
        print("\nInserting training courses...")
        for course_name, desc, duration, is_mandatory, compliance_period in courses:
            query = """
            INSERT INTO training_courses (course_name, course_description, duration_hours, 
                                         is_mandatory, compliance_period_days)
            VALUES (:name, :desc, :duration, :mandatory, :period)
            ON CONFLICT DO NOTHING
            """
            db.execute_non_query(query, {
                'name': course_name,
                'desc': desc,
                'duration': duration,
                'mandatory': is_mandatory,
                'period': compliance_period
            })
        print(f"Inserted {len(courses)} courses")
        
        # Insert Employees
        print("\nInserting employees...")
        for emp_name, email, dept_id, job_title, hire_date in employees:
            query = """
            INSERT INTO employees (employee_name, email, department_id, job_title, hire_date, status)
            VALUES (:name, :email, :dept, :title, :hire, 'active')
            ON CONFLICT (email) DO NOTHING
            """
            db.execute_non_query(query, {
                'name': emp_name,
                'email': email,
                'dept': dept_id,
                'title': job_title,
                'hire': hire_date
            })
        print(f"Inserted {len(employees)} employees")
        
        # Generate Training Assignments and Completions
        print("\nGenerating training assignments and completions...")
        
        # Get employee IDs
        emp_result = db.execute_query("SELECT employee_id FROM employees LIMIT 15")
        employee_ids = emp_result['employee_id'].tolist()
        
        # Assign mandatory trainings to all employees
        mandatory_courses = [1, 2, 3]  # Workplace Safety, Code of Conduct, Data Privacy
        
        assignments_created = 0
        completions_created = 0
        
        for emp_id in employee_ids:
            # Mandatory trainings
            for course_id in mandatory_courses:
                assigned_date = datetime.now() - timedelta(days=random.randint(180, 365))
                due_date = assigned_date + timedelta(days=30)
                
                # Insert assignment
                query = """
                INSERT INTO training_assignments (employee_id, course_id, assigned_date, 
                                                 due_date, assigned_by, status)
                VALUES (:emp, :course, :assigned, :due, 'System', :status)
                RETURNING assignment_id
                """
                
                # 80% completion rate for mandatory
                completed = random.random() < 0.8
                status = 'completed' if completed else ('overdue' if datetime.now() > due_date else 'pending')
                
                result = db.execute_query(query, {
                    'emp': emp_id,
                    'course': course_id,
                    'assigned': assigned_date.date(),
                    'due': due_date.date(),
                    'status': status
                })
                
                assignments_created += 1
                
                if completed:
                    assignment_id = result.iloc[0]['assignment_id']
                    completion_date = assigned_date + timedelta(days=random.randint(1, 25))
                    score = round(random.uniform(75, 100), 2)
                    time_spent = round(random.uniform(1.5, 3.5), 2)
                    
                    comp_query = """
                    INSERT INTO training_completions (assignment_id, employee_id, course_id,
                                                     completion_date, score, time_spent_hours,
                                                     completion_status)
                    VALUES (:assign, :emp, :course, :date, :score, :time, 'passed')
                    """
                    db.execute_non_query(comp_query, {
                        'assign': assignment_id,
                        'emp': emp_id,
                        'course': course_id,
                        'date': completion_date.date(),
                        'score': score,
                        'time': time_spent
                    })
                    completions_created += 1
            
            # Optional trainings (random selection)
            optional_courses = [4, 5, 6, 7, 8, 9, 10]
            num_optional = random.randint(2, 5)
            selected_optional = random.sample(optional_courses, num_optional)
            
            for course_id in selected_optional:
                assigned_date = datetime.now() - timedelta(days=random.randint(30, 180))
                
                query = """
                INSERT INTO training_assignments (employee_id, course_id, assigned_date, 
                                                 assigned_by, status)
                VALUES (:emp, :course, :assigned, 'Manager', :status)
                RETURNING assignment_id
                """
                
                # 60% completion rate for optional
                completed = random.random() < 0.6
                status = 'completed' if completed else 'pending'
                
                result = db.execute_query(query, {
                    'emp': emp_id,
                    'course': course_id,
                    'assigned': assigned_date.date(),
                    'status': status
                })
                
                assignments_created += 1
                
                if completed:
                    assignment_id = result.iloc[0]['assignment_id']
                    completion_date = assigned_date + timedelta(days=random.randint(1, 60))
                    score = round(random.uniform(60, 100), 2)
                    time_spent = round(random.uniform(4, 20), 2)
                    
                    comp_query = """
                    INSERT INTO training_completions (assignment_id, employee_id, course_id,
                                                     completion_date, score, time_spent_hours,
                                                     completion_status)
                    VALUES (:assign, :emp, :course, :date, :score, :time, :status)
                    """
                    db.execute_non_query(comp_query, {
                        'assign': assignment_id,
                        'emp': emp_id,
                        'course': course_id,
                        'date': completion_date.date(),
                        'score': score,
                        'time': time_spent,
                        'status': 'passed' if score >= 70 else 'failed'
                    })
                    completions_created += 1
        
        print(f"Created {assignments_created} training assignments")
        print(f"Created {completions_created} training completions")
        
        print("\n✅ Sample data loaded successfully!")
        print("\nYou can now run the dashboard or generate reports.")
        
    except Exception as e:
        print(f"\n❌ Error loading sample data: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        db.disconnect()


if __name__ == '__main__':
    load_sample_data()
