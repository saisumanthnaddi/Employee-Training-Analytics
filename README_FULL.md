# Employee Training Analytics

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

A comprehensive analytics solution for monitoring employee training completion, participation, and compliance with interactive dashboards and automated reporting.

## 🎯 Features

### 📊 Interactive Dashboard
- Real-time training metrics and KPIs
- Department-level performance analysis
- Course effectiveness visualization
- Engagement trend analysis
- Compliance monitoring with alerts

### 📈 Advanced Analytics
- Training completion rates by department/course
- Employee progress tracking
- Time-to-complete analysis
- Top performer identification
- Participation trend analysis
- Engagement level classification

### 📋 Compliance Management
- Mandatory training tracking
- Overdue training identification
- Priority-based alerts (Critical/High/Medium)
- Department compliance rates
- Automated compliance reporting

### 📄 Report Generation
- Excel, CSV, and HTML output formats
- Completion reports
- Compliance reports
- Engagement metrics reports
- Customizable report templates

### 🔍 SQL Analytics
- Optimized PostgreSQL/MySQL queries
- Pre-built analysis templates
- Training completion queries
- Compliance monitoring queries
- Engagement metrics queries

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- PostgreSQL or MySQL database
- Git (for cloning repository)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/your-username/employee-training-analytics.git
cd employee-training-analytics
```

2. **Create virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your database credentials
```

5. **Set up database**
```bash
# Run the schema SQL file in your database
psql -U your_username -d training_db -f sql/schema.sql
```

6. **(Optional) Load sample data**
```bash
python scripts/load_sample_data.py
```

### Usage

#### Launch Dashboard
```bash
python main.py dashboard
```
Visit `http://localhost:8050` in your browser

#### Generate Reports
```bash
# All reports
python main.py report --type all

# Specific reports
python main.py report --type completion
python main.py report --type compliance
python main.py report --type engagement
```

#### Run Analytics
```bash
# Summary view
python main.py analyze --type summary

# Department analysis
python main.py analyze --type departments

# Compliance check
python main.py analyze --type compliance

# Trend analysis
python main.py analyze --type trends
```

## 📁 Project Structure

```
Employee-Training-Analytics/
├── main.py                      # Main application entry point
├── config.py                    # Configuration settings
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
├── README.md                    # This file
├── QUICKSTART.md                # Quick start guide
├── CONTRIBUTING.md              # Contribution guidelines
├── GIT_SETUP.md                 # Git repository setup guide
├── CHANGELOG.md                 # Version history
├── LICENSE                      # MIT License
├── .gitignore                   # Git ignore rules
│
├── sql/                         # SQL queries
│   ├── schema.sql              # Database schema
│   ├── training_completion.sql # Completion analysis queries
│   ├── compliance_report.sql   # Compliance monitoring queries
│   └── engagement_metrics.sql  # Engagement analysis queries
│
├── src/                         # Source code
│   ├── __init__.py
│   ├── database/               # Database layer
│   │   ├── __init__.py
│   │   └── db_connector.py    # Database connection handler
│   ├── analytics/              # Analytics modules
│   │   ├── __init__.py
│   │   ├── training_analyzer.py    # Training data analysis
│   │   └── metrics_calculator.py   # KPI calculations
│   ├── dashboards/             # Dashboard components
│   │   ├── __init__.py
│   │   ├── dashboard_app.py   # Dash application
│   │   └── visualizations.py  # Chart components
│   └── reports/                # Report generation
│       ├── __init__.py
│       └── report_generator.py # Report generation logic
│
├── scripts/                     # Utility scripts
│   └── load_sample_data.py    # Sample data loader
│
├── tests/                       # Test suite
│   ├── __init__.py
│   ├── conftest.py            # Test configuration
│   ├── test_db_connector.py   # Database tests
│   └── test_training_analyzer.py # Analytics tests
│
├── data/                        # Sample data
│   └── sample_training_data.csv
│
└── exports/                     # Generated reports output
    └── .gitkeep
```

## 📊 Key Metrics

- **Completion Rate**: Percentage of assigned trainings completed
- **Compliance Rate**: Percentage meeting mandatory training requirements
- **Engagement Level**: Active participation classification
- **Time to Complete**: Average days from assignment to completion
- **Participation Rate**: Percentage of employees actively training

## 🔧 Configuration

Edit `.env` file:

```env
# Database
DB_TYPE=postgresql
DB_HOST=localhost
DB_PORT=5432
DB_NAME=training_db
DB_USER=your_username
DB_PASSWORD=your_password

# Dashboard
DASH_HOST=0.0.0.0
DASH_PORT=8050
DASH_DEBUG=True

# Reports
REPORT_OUTPUT_DIR=exports
REPORT_TIMEZONE=UTC
```

## 🗄️ Database Schema

### Core Tables
- `departments` - Department information
- `employees` - Employee details
- `training_courses` - Available training courses
- `training_assignments` - Course assignments to employees
- `training_completions` - Completion records with scores

### Views
- `v_active_employees` - Active employees with department info
- `v_training_assignments_detail` - Detailed assignment information

See [sql/schema.sql](sql/schema.sql) for complete schema.

## 🧪 Testing

Run tests:
```bash
pytest tests/
```

Run with coverage:
```bash
pytest --cov=src tests/
```

## 📚 Documentation

- [Quick Start Guide](QUICKSTART.md) - Get started in 5 minutes
- [Contributing Guide](CONTRIBUTING.md) - How to contribute
- [Git Setup Guide](GIT_SETUP.md) - Setting up GitHub repository
- [Changelog](CHANGELOG.md) - Version history

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Plotly](https://plotly.com/) and [Dash](https://dash.plotly.com/)
- Database connectivity via [SQLAlchemy](https://www.sqlalchemy.org/)
- Data analysis with [Pandas](https://pandas.pydata.org/)

## 📧 Support

- Create an [Issue](../../issues) for bug reports or feature requests
- Check [Discussions](../../discussions) for Q&A and community support

## 🚦 Project Status

**Status**: Active Development  
**Version**: 1.0.0  
**Last Updated**: March 2026

---

Made with ❤️ for better training analytics
