"""
Employee Training Analytics - Main Application
Provides command-line interface for running analytics, dashboards, and reports
"""
import argparse
import sys
from datetime import datetime
from config import Config
from src.database.db_connector import DatabaseConnector
from src.analytics.training_analyzer import TrainingAnalyzer
from src.analytics.metrics_calculator import MetricsCalculator
from src.dashboards.dashboard_app import DashboardApp
from src.reports.report_generator import ReportGenerator


def run_dashboard():
    """Launch the interactive dashboard"""
    print("Starting Employee Training Analytics Dashboard...")
    print(f"Dashboard will be available at: http://{Config.DASH_HOST}:{Config.DASH_PORT}")
    
    app = DashboardApp()
    app.run()


def generate_reports(report_type='all'):
    """Generate analytics reports"""
    print(f"Generating {report_type} reports...")
    
    db = DatabaseConnector()
    report_gen = ReportGenerator(db)
    
    if report_type in ['all', 'completion']:
        print("Generating Training Completion Report...")
        report_gen.generate_completion_report()
    
    if report_type in ['all', 'compliance']:
        print("Generating Compliance Report...")
        report_gen.generate_compliance_report()
    
    if report_type in ['all', 'engagement']:
        print("Generating Engagement Metrics Report...")
        report_gen.generate_engagement_report()
    
    print(f"Reports saved to: {Config.REPORT_OUTPUT_DIR}")


def run_analysis(analysis_type='summary'):
    """Run analytics and display results"""
    print(f"Running {analysis_type} analysis...")
    
    db = DatabaseConnector()
    analyzer = TrainingAnalyzer(db)
    calculator = MetricsCalculator(db)
    
    if analysis_type == 'summary':
        print("\n=== TRAINING ANALYTICS SUMMARY ===\n")
        
        # Overall metrics
        metrics = calculator.calculate_overall_metrics()
        print(f"Total Active Employees: {metrics.get('total_employees', 0)}")
        print(f"Overall Completion Rate: {metrics.get('completion_rate', 0)}%")
        print(f"Compliance Rate: {metrics.get('compliance_rate', 0)}%")
        print(f"Total Trainings Completed: {metrics.get('total_completions', 0)}")
        
        # Top department
        dept_stats = analyzer.get_department_stats()
        if not dept_stats.empty:
            top_dept = dept_stats.iloc[0]
            print(f"\nTop Performing Department: {top_dept.get('department_name', 'N/A')}")
            print(f"Department Completion Rate: {top_dept.get('completion_rate_percent', 0)}%")
    
    elif analysis_type == 'departments':
        print("\n=== DEPARTMENT ANALYSIS ===\n")
        dept_stats = analyzer.get_department_stats()
        print(dept_stats.to_string(index=False))
    
    elif analysis_type == 'compliance':
        print("\n=== COMPLIANCE ANALYSIS ===\n")
        compliance = analyzer.get_compliance_summary()
        print(compliance.to_string(index=False))
    
    elif analysis_type == 'trends':
        print("\n=== TRAINING TRENDS ===\n")
        trends = analyzer.get_completion_trends()
        print(trends.to_string(index=False))


def main():
    """Main application entry point"""
    parser = argparse.ArgumentParser(
        description='Employee Training Analytics - Monitor and analyze employee training data'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Dashboard command
    dashboard_parser = subparsers.add_parser('dashboard', help='Launch interactive dashboard')
    
    # Report generation command
    report_parser = subparsers.add_parser('report', help='Generate reports')
    report_parser.add_argument(
        '--type',
        choices=['all', 'completion', 'compliance', 'engagement'],
        default='all',
        help='Type of report to generate'
    )
    
    # Analysis command
    analysis_parser = subparsers.add_parser('analyze', help='Run analytics')
    analysis_parser.add_argument(
        '--type',
        choices=['summary', 'departments', 'compliance', 'trends'],
        default='summary',
        help='Type of analysis to run'
    )
    
    args = parser.parse_args()
    
    if args.command == 'dashboard':
        run_dashboard()
    elif args.command == 'report':
        generate_reports(args.type)
    elif args.command == 'analyze':
        run_analysis(args.type)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
