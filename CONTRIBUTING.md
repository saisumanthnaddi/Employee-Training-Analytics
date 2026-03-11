# Contributing to Employee Training Analytics

We welcome contributions to the Employee Training Analytics project! This document provides guidelines for contributing.

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- A clear title and description
- Steps to reproduce the issue
- Expected vs actual behavior
- Your environment details (OS, Python version, database)
- Screenshots if applicable

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:
- A clear title and detailed description
- Why this enhancement would be useful
- Possible implementation approaches

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Make your changes** following our coding standards
3. **Add tests** if applicable
4. **Update documentation** as needed
5. **Ensure all tests pass**
6. **Submit a pull request**

## Development Setup

1. Clone your fork:
```bash
git clone https://github.com/your-username/Employee-Training-Analytics.git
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

4. Set up your database and configure `.env` file

5. Run tests:
```bash
python -m pytest tests/
```

## Coding Standards

### Python Style Guide

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and single-purpose
- Maximum line length: 100 characters

### SQL Style Guide

- Use uppercase for SQL keywords
- Use meaningful table and column aliases
- Add comments for complex queries
- Indent nested queries properly
- Use CTEs for better readability

### Commit Messages

- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- First line should be 50 characters or less
- Reference issues and pull requests when relevant

Example:
```
Add employee engagement metrics dashboard

- Create new visualizations for engagement tracking
- Add engagement metrics calculation module
- Update dashboard with engagement tab

Closes #123
```

## Project Structure

```
Employee-Training-Analytics/
├── src/              # Source code
│   ├── database/     # Database connectivity
│   ├── analytics/    # Analytics and calculations
│   ├── dashboards/   # Dashboard components
│   └── reports/      # Report generation
├── sql/              # SQL queries
├── tests/            # Test files
└── docs/             # Documentation
```

## Testing

- Write unit tests for new functions
- Ensure existing tests still pass
- Aim for good code coverage
- Test edge cases and error handling

## Documentation

- Update README.md for new features
- Add docstrings to new functions/classes
- Update API documentation if applicable
- Include examples for complex features

## Questions?

Feel free to create an issue for:
- Questions about the codebase
- Clarification on contribution process
- Feature discussions

Thank you for contributing! 🎉
