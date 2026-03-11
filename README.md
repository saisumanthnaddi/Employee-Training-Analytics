# Employee Training Analytics

A comprehensive analytics solution for monitoring employee training completion, participation, and compliance. This system analyzes training data through SQL queries and generates interactive engagement dashboards.

## Features

- **Training Completion Analysis**: Track completion rates across departments, roles, and time periods
- **Compliance Monitoring**: Identify employees who are overdue or non-compliant with mandatory trainings
- **Engagement Metrics**: Analyze participation trends and training effectiveness
- **Interactive Dashboards**: Real-time visualization of training metrics and KPIs
- **Automated Reports**: Generate scheduled reports for stakeholders

## Project Structure

```
Employee-Training-Analytics/
├── main.py                      # Main application entry point
├── config.py                    # Configuration settings
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
├── sql/                         # SQL queries
│   ├── training_completion.sql
│   ├── compliance_report.sql
│   ├── engagement_metrics.sql
│   └── schema.sql
├── src/
│   ├── database/
│   │   └── db_connector.py     # Database connection handler
│   ├── analytics/
│   │   ├── training_analyzer.py # Training data analysis
│   │   └── metrics_calculator.py # KPI calculations
│   ├── dashboards/
│   │   ├── dashboard_app.py     # Dash application
│   │   └── visualizations.py    # Chart components
│   └── reports/
│       └── report_generator.py  # Report generation
├── data/                        # Sample data (optional)
│   └── sample_training_data.csv
└── exports/                     # Generated reports output
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Employee-Training-Analytics
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your database credentials
```

## Configuration

Edit the `.env` file with your database connection details:

```
DB_TYPE=postgresql
DB_HOST=localhost
DB_PORT=5432
DB_NAME=training_db
DB_USER=your_username
DB_PASSWORD=your_password
```

## Usage

### Run the Dashboard

Launch the interactive dashboard:

```bash
python main.py dashboard
```

Access the dashboard at `http://localhost:8050`

### Generate Reports

Generate all reports:

```bash
python main.py report --type all
```

Generate specific reports:

```bash
python main.py report --type completion
python main.py report --type compliance
python main.py report --type engagement
```

Reports are saved to the `exports/` directory in Excel, CSV, or HTML format.

### Run Analytics

View summary analytics:

```bash
python main.py analyze --type summary
```

Other analysis options:

```bash
python main.py analyze --type departments
python main.py analyze --type compliance
python main.py analyze --type trends
```

## SQL Queries

The `sql/` folder contains optimized queries for:

- **training_completion.sql**: Overall completion rates and trends
- **compliance_report.sql**: Compliance status and overdue trainings
- **engagement_metrics.sql**: Participation patterns and engagement scores
- **schema.sql**: Database schema definition

## Key Metrics

- **Completion Rate**: Percentage of assigned trainings completed
- **Compliance Score**: Percentage of employees meeting mandatory training requirements
- **Average Time to Complete**: Time taken from assignment to completion
- **Engagement Rate**: Active participation in training programs
- **Overdue Count**: Number of overdue training assignments

## Dashboard Features

- Real-time completion rates by department
- Training compliance heatmap
- Trend analysis over time
- Employee participation rankings
- Course effectiveness metrics
- Exportable reports

## Database Schema

The system expects the following key tables:
- `employees`: Employee information
- `training_courses`: Available training courses
- `training_assignments`: Course assignments to employees
- `training_completions`: Completion records
- `departments`: Department information

See `sql/schema.sql` for complete schema definition.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Contact

For questions or support, please open an issue in the repository.
