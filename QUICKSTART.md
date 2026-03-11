# Quick Start Guide

Get started with Employee Training Analytics in 5 minutes!

## Prerequisites

- Python 3.8 or higher
- PostgreSQL or MySQL database
- Git

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Employee-Training-Analytics
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

Create a `.env` file in the project root:

```env
# Database Configuration
DB_TYPE=postgresql
DB_HOST=localhost
DB_PORT=5432
DB_NAME=training_db
DB_USER=your_username
DB_PASSWORD=your_password

# Dashboard Configuration
DASH_HOST=0.0.0.0
DASH_PORT=8050
DASH_DEBUG=True

# Report Configuration
REPORT_OUTPUT_DIR=exports
REPORT_TIMEZONE=UTC
```

### 5. Set Up Database

Run the schema creation script:

```bash
# Connect to your database and run:
psql -U your_username -d training_db -f sql/schema.sql
```

Or use your preferred database client to execute the SQL in `sql/schema.sql`.

### 6. (Optional) Load Sample Data

If you want to test with sample data, you can import the provided sample CSV:

```bash
python scripts/load_sample_data.py
```

## Usage

### Launch the Dashboard

```bash
python main.py dashboard
```

Then open your browser to: `http://localhost:8050`

### Run Analytics

```bash
# View summary analytics
python main.py analyze --type summary

# View department analysis
python main.py analyze --type departments

# View compliance analysis
python main.py analyze --type compliance

# View trends
python main.py analyze --type trends
```

### Generate Reports

```bash
# Generate all reports
python main.py report --type all

# Generate specific reports
python main.py report --type completion
python main.py report --type compliance
python main.py report --type engagement
```

Reports are saved to the `exports/` directory.

## First Steps

1. **Explore the Dashboard**: Navigate through different tabs to see various analytics views
2. **Check Compliance**: Review the compliance tab to identify any overdue trainings
3. **Generate a Report**: Create your first Excel or HTML report
4. **Customize Queries**: Modify SQL queries in the `sql/` folder to match your needs

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Review [CONTRIBUTING.md](CONTRIBUTING.md) if you want to contribute
- Explore the SQL queries in the `sql/` folder
- Customize the dashboard visualizations in `src/dashboards/`

## Common Issues

### Database Connection Failed

- Verify your database is running
- Check credentials in `.env` file
- Ensure the database exists

### Module Not Found Error

- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

### Dashboard Won't Start

- Check if port 8050 is already in use
- Change `DASH_PORT` in `.env` file

## Getting Help

- Check the [README.md](README.md) for detailed documentation
- Review existing [GitHub Issues](../../issues)
- Create a new issue if you need help

Happy analyzing! 📊
