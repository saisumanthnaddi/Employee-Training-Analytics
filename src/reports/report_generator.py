"""
Report Generator Module
Generates training analytics reports in various formats
"""
import os
import pandas as pd
from datetime import datetime
from jinja2 import Template
from config import Config
from src.analytics.training_analyzer import TrainingAnalyzer
from src.analytics.metrics_calculator import MetricsCalculator


class ReportGenerator:
    """Generates training analytics reports"""
    
    def __init__(self, db_connector):
        """
        Initialize ReportGenerator
        
        Args:
            db_connector: DatabaseConnector instance
        """
        self.db = db_connector
        self.analyzer = TrainingAnalyzer(db_connector)
        self.calculator = MetricsCalculator(db_connector)
        self.output_dir = Config.REPORT_OUTPUT_DIR
        
        # Create output directory if it doesn't exist
        os.makedirs(self.output_dir, exist_ok=True)
    
    def generate_completion_report(self, output_format='excel'):
        """
        Generate training completion report
        
        Args:
            output_format (str): 'excel', 'csv', or 'html'
        """
        print("Generating completion report...")
        
        # Fetch data
        overall_summary = self.analyzer.get_completion_summary()
        dept_stats = self.analyzer.get_department_stats()
        course_perf = self.analyzer.get_course_performance()
        employee_progress = self.analyzer.get_employee_progress()
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if output_format == 'excel':
            filename = f"training_completion_report_{timestamp}.xlsx"
            filepath = os.path.join(self.output_dir, filename)
            
            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                overall_summary.to_excel(writer, sheet_name='Summary', index=False)
                dept_stats.to_excel(writer, sheet_name='By Department', index=False)
                course_perf.to_excel(writer, sheet_name='By Course', index=False)
                employee_progress.to_excel(writer, sheet_name='Employee Progress', index=False)
            
            print(f"Excel report saved: {filepath}")
            
        elif output_format == 'csv':
            # Save as separate CSV files
            overall_summary.to_csv(os.path.join(self.output_dir, f"completion_summary_{timestamp}.csv"), index=False)
            dept_stats.to_csv(os.path.join(self.output_dir, f"completion_by_dept_{timestamp}.csv"), index=False)
            course_perf.to_csv(os.path.join(self.output_dir, f"completion_by_course_{timestamp}.csv"), index=False)
            employee_progress.to_csv(os.path.join(self.output_dir, f"employee_progress_{timestamp}.csv"), index=False)
            
            print(f"CSV reports saved to: {self.output_dir}")
        
        elif output_format == 'html':
            filename = f"training_completion_report_{timestamp}.html"
            filepath = os.path.join(self.output_dir, filename)
            
            html_content = self._create_html_report(
                title="Training Completion Report",
                sections=[
                    ("Overall Summary", overall_summary),
                    ("Department Statistics", dept_stats),
                    ("Course Performance", course_perf),
                    ("Employee Progress (Top 20)", employee_progress.head(20))
                ]
            )
            
            with open(filepath, 'w') as f:
                f.write(html_content)
            
            print(f"HTML report saved: {filepath}")
    
    def generate_compliance_report(self, output_format='excel'):
        """
        Generate compliance report
        
        Args:
            output_format (str): 'excel', 'csv', or 'html'
        """
        print("Generating compliance report...")
        
        # Fetch data
        compliance_summary = self.analyzer.get_compliance_summary()
        compliance_by_dept = self.calculator.calculate_compliance_by_department()
        overdue_trainings = self.analyzer.get_overdue_trainings()
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if output_format == 'excel':
            filename = f"compliance_report_{timestamp}.xlsx"
            filepath = os.path.join(self.output_dir, filename)
            
            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                compliance_summary.to_excel(writer, sheet_name='Summary', index=False)
                compliance_by_dept.to_excel(writer, sheet_name='By Department', index=False)
                overdue_trainings.to_excel(writer, sheet_name='Overdue Trainings', index=False)
            
            print(f"Excel report saved: {filepath}")
            
        elif output_format == 'csv':
            compliance_summary.to_csv(os.path.join(self.output_dir, f"compliance_summary_{timestamp}.csv"), index=False)
            compliance_by_dept.to_csv(os.path.join(self.output_dir, f"compliance_by_dept_{timestamp}.csv"), index=False)
            overdue_trainings.to_csv(os.path.join(self.output_dir, f"overdue_trainings_{timestamp}.csv"), index=False)
            
            print(f"CSV reports saved to: {self.output_dir}")
        
        elif output_format == 'html':
            filename = f"compliance_report_{timestamp}.html"
            filepath = os.path.join(self.output_dir, filename)
            
            html_content = self._create_html_report(
                title="Training Compliance Report",
                sections=[
                    ("Compliance Summary", compliance_summary),
                    ("Compliance by Department", compliance_by_dept),
                    ("Overdue Trainings", overdue_trainings)
                ]
            )
            
            with open(filepath, 'w') as f:
                f.write(html_content)
            
            print(f"HTML report saved: {filepath}")
    
    def generate_engagement_report(self, output_format='excel'):
        """
        Generate engagement metrics report
        
        Args:
            output_format (str): 'excel', 'csv', or 'html'
        """
        print("Generating engagement report...")
        
        # Fetch data
        engagement_metrics = self.calculator.calculate_engagement_metrics()
        course_effectiveness = self.calculator.calculate_course_effectiveness()
        top_performers = self.analyzer.get_top_performers()
        time_to_complete = self.calculator.calculate_time_to_complete()
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if output_format == 'excel':
            filename = f"engagement_report_{timestamp}.xlsx"
            filepath = os.path.join(self.output_dir, filename)
            
            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                engagement_metrics.to_excel(writer, sheet_name='Engagement Trends', index=False)
                course_effectiveness.to_excel(writer, sheet_name='Course Effectiveness', index=False)
                top_performers.to_excel(writer, sheet_name='Top Performers', index=False)
                time_to_complete.to_excel(writer, sheet_name='Time to Complete', index=False)
            
            print(f"Excel report saved: {filepath}")
            
        elif output_format == 'csv':
            engagement_metrics.to_csv(os.path.join(self.output_dir, f"engagement_metrics_{timestamp}.csv"), index=False)
            course_effectiveness.to_csv(os.path.join(self.output_dir, f"course_effectiveness_{timestamp}.csv"), index=False)
            top_performers.to_csv(os.path.join(self.output_dir, f"top_performers_{timestamp}.csv"), index=False)
            time_to_complete.to_csv(os.path.join(self.output_dir, f"time_to_complete_{timestamp}.csv"), index=False)
            
            print(f"CSV reports saved to: {self.output_dir}")
        
        elif output_format == 'html':
            filename = f"engagement_report_{timestamp}.html"
            filepath = os.path.join(self.output_dir, filename)
            
            html_content = self._create_html_report(
                title="Employee Engagement Report",
                sections=[
                    ("Engagement Metrics", engagement_metrics),
                    ("Course Effectiveness", course_effectiveness),
                    ("Top Performers", top_performers),
                    ("Time to Complete", time_to_complete)
                ]
            )
            
            with open(filepath, 'w') as f:
                f.write(html_content)
            
            print(f"HTML report saved: {filepath}")
    
    def _create_html_report(self, title, sections):
        """
        Create HTML report from data sections
        
        Args:
            title (str): Report title
            sections (list): List of tuples (section_name, dataframe)
        
        Returns:
            str: HTML content
        """
        template = Template("""
<!DOCTYPE html>
<html>
<head>
    <title>{{ title }}</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }
        .header {
            background-color: #2c3e50;
            color: white;
            padding: 20px;
            text-align: center;
            border-radius: 5px;
        }
        .section {
            background-color: white;
            margin: 20px 0;
            padding: 20px;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        h2 {
            color: #2c3e50;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 10px;
        }
        th {
            background-color: #3498db;
            color: white;
            padding: 12px;
            text-align: left;
        }
        td {
            padding: 10px;
            border-bottom: 1px solid #ddd;
        }
        tr:hover {
            background-color: #f5f5f5;
        }
        .footer {
            text-align: center;
            margin-top: 30px;
            color: #7f8c8d;
            font-size: 12px;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>{{ title }}</h1>
        <p>Generated on: {{ timestamp }}</p>
    </div>
    
    {% for section_name, table_html in sections %}
    <div class="section">
        <h2>{{ section_name }}</h2>
        {{ table_html }}
    </div>
    {% endfor %}
    
    <div class="footer">
        <p>Employee Training Analytics System</p>
    </div>
</body>
</html>
        """)
        
        # Convert DataFrames to HTML tables
        html_sections = []
        for section_name, df in sections:
            table_html = df.to_html(index=False, classes='data-table', border=0)
            html_sections.append((section_name, table_html))
        
        return template.render(
            title=title,
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            sections=html_sections
        )
    
    def generate_all_reports(self, output_format='excel'):
        """Generate all reports"""
        print("Generating all reports...")
        self.generate_completion_report(output_format)
        self.generate_compliance_report(output_format)
        self.generate_engagement_report(output_format)
        print("All reports generated successfully!")
