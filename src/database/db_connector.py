"""
Database Connector Module
Handles database connections and SQL query execution
"""
import os
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from config import Config


class DatabaseConnector:
    """Manages database connections and query execution"""
    
    def __init__(self):
        """Initialize database connection"""
        self.engine = None
        self.connection = None
        self.connect()
    
    def connect(self):
        """Establish database connection"""
        try:
            database_url = Config.get_database_url()
            self.engine = create_engine(database_url, pool_pre_ping=True)
            self.connection = self.engine.connect()
            print(f"Connected to database: {Config.DB_NAME}")
        except SQLAlchemyError as e:
            print(f"Error connecting to database: {e}")
            raise
    
    def disconnect(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
        if self.engine:
            self.engine.dispose()
        print("Database connection closed")
    
    def execute_query(self, query, params=None):
        """
        Execute SQL query and return results as DataFrame
        
        Args:
            query (str): SQL query to execute
            params (dict): Query parameters (optional)
        
        Returns:
            pandas.DataFrame: Query results
        """
        try:
            if params:
                result = pd.read_sql(text(query), self.connection, params=params)
            else:
                result = pd.read_sql(query, self.connection)
            return result
        except SQLAlchemyError as e:
            print(f"Error executing query: {e}")
            raise
    
    def execute_query_from_file(self, sql_file_path, params=None):
        """
        Execute SQL query from file
        
        Args:
            sql_file_path (str): Path to SQL file
            params (dict): Query parameters (optional)
        
        Returns:
            pandas.DataFrame: Query results
        """
        try:
            with open(sql_file_path, 'r') as file:
                query = file.read()
            return self.execute_query(query, params)
        except FileNotFoundError:
            print(f"SQL file not found: {sql_file_path}")
            raise
        except Exception as e:
            print(f"Error reading SQL file: {e}")
            raise
    
    def execute_multiple_queries_from_file(self, sql_file_path, params=None):
        """
        Execute multiple SQL queries from file (separated by semicolons)
        Returns results from the first SELECT query
        
        Args:
            sql_file_path (str): Path to SQL file
            params (dict): Query parameters (optional)
        
        Returns:
            list: List of DataFrames for each SELECT query
        """
        try:
            with open(sql_file_path, 'r') as file:
                sql_content = file.read()
            
            # Split queries by semicolon and filter out comments
            queries = [q.strip() for q in sql_content.split(';') if q.strip() and not q.strip().startswith('--')]
            
            results = []
            for query in queries:
                if query.upper().startswith('SELECT'):
                    result = self.execute_query(query, params)
                    results.append(result)
            
            return results
        except FileNotFoundError:
            print(f"SQL file not found: {sql_file_path}")
            raise
        except Exception as e:
            print(f"Error processing SQL file: {e}")
            raise
    
    def execute_non_query(self, query, params=None):
        """
        Execute non-SELECT SQL query (INSERT, UPDATE, DELETE, CREATE)
        
        Args:
            query (str): SQL query to execute
            params (dict): Query parameters (optional)
        
        Returns:
            int: Number of rows affected
        """
        try:
            if params:
                result = self.connection.execute(text(query), params)
            else:
                result = self.connection.execute(text(query))
            self.connection.commit()
            return result.rowcount
        except SQLAlchemyError as e:
            self.connection.rollback()
            print(f"Error executing non-query: {e}")
            raise
    
    def test_connection(self):
        """Test database connection"""
        try:
            result = self.execute_query("SELECT 1 as test")
            return result.iloc[0]['test'] == 1
        except Exception as e:
            print(f"Connection test failed: {e}")
            return False
    
    def __enter__(self):
        """Context manager entry"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.disconnect()
