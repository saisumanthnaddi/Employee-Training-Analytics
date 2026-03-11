"""
Test configuration and fixtures
"""
import pytest
from unittest.mock import Mock
import pandas as pd


@pytest.fixture
def mock_db_connector():
    """Create a mock database connector"""
    mock_db = Mock()
    mock_db.execute_query.return_value = pd.DataFrame()
    return mock_db


@pytest.fixture
def sample_employee_data():
    """Sample employee data for testing"""
    return pd.DataFrame({
        'employee_id': [1, 2, 3],
        'employee_name': ['John Doe', 'Jane Smith', 'Bob Johnson'],
        'department_name': ['Engineering', 'Sales', 'HR'],
        'status': ['active', 'active', 'active']
    })


@pytest.fixture
def sample_training_data():
    """Sample training data for testing"""
    return pd.DataFrame({
        'course_id': [1, 2, 3],
        'course_name': ['Safety', 'Compliance', 'Leadership'],
        'is_mandatory': [True, True, False],
        'duration_hours': [2.0, 1.5, 10.0]
    })


@pytest.fixture
def sample_completion_data():
    """Sample completion data for testing"""
    return pd.DataFrame({
        'completion_id': [1, 2, 3],
        'employee_id': [1, 2, 1],
        'course_id': [1, 1, 2],
        'score': [95.0, 87.5, 92.0],
        'completion_status': ['passed', 'passed', 'passed']
    })
