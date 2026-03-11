"""
Tests for Training Analyzer module
"""
import pytest
from unittest.mock import Mock, MagicMock
import pandas as pd
from src.analytics.training_analyzer import TrainingAnalyzer


class TestTrainingAnalyzer:
    """Test cases for TrainingAnalyzer"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.mock_db = Mock()
        self.analyzer = TrainingAnalyzer(self.mock_db)
    
    def test_get_completion_summary(self):
        """Test completion summary retrieval"""
        # Mock return data
        mock_data = pd.DataFrame({
            'total_assignments': [100],
            'completed_assignments': [75],
            'completion_rate_percent': [75.0]
        })
        self.mock_db.execute_query.return_value = mock_data
        
        result = self.analyzer.get_completion_summary()
        
        assert not result.empty
        assert result.iloc[0]['completion_rate_percent'] == 75.0
        self.mock_db.execute_query.assert_called_once()
    
    def test_get_department_stats(self):
        """Test department statistics retrieval"""
        mock_data = pd.DataFrame({
            'department_name': ['Engineering', 'Sales'],
            'total_assignments': [50, 30],
            'completed_assignments': [40, 25],
            'completion_rate_percent': [80.0, 83.33]
        })
        self.mock_db.execute_query.return_value = mock_data
        
        result = self.analyzer.get_department_stats()
        
        assert len(result) == 2
        assert 'Engineering' in result['department_name'].values
    
    def test_get_overdue_trainings(self):
        """Test overdue trainings retrieval"""
        mock_data = pd.DataFrame({
            'employee_name': ['John Doe'],
            'course_name': ['Safety Training'],
            'days_overdue': [15],
            'priority': ['Medium']
        })
        self.mock_db.execute_query.return_value = mock_data
        
        result = self.analyzer.get_overdue_trainings()
        
        assert not result.empty
        assert result.iloc[0]['days_overdue'] == 15


# Add more test cases as needed
