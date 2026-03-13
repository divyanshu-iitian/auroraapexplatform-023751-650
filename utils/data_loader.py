# utils/data_loader.py

import pandas as pd
import numpy as np
from sqlalchemy import create_engine

def load_data_from_csv(file_path):
    """
    Loads data from a CSV file and returns a pandas DataFrame.
    
    Args:
        file_path (str): The path to the CSV file.
    
    Returns:
        pandas.DataFrame: The loaded data as a pandas DataFrame.
    """
    try:
        data = pd.read_csv(file_path)
        return data
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return pd.DataFrame()
    except pd.errors.EmptyDataError:
        print(f"Error: File {file_path} is empty.")
        return pd.DataFrame()
    except Exception as e:
        print(f"An error occurred while loading the file: {e}")
        return pd.DataFrame()

def load_data_from_database(db_uri, query):
    """
    Loads data from a database using a SQL query and returns a pandas DataFrame.
    
    Args:
        db_uri (str): The database URI (e.g., 'sqlite:///database.db').
        query (str): The SQL query to execute.
    
    Returns:
        pandas.DataFrame: The loaded data as a pandas DataFrame.
    """
    try:
        engine = create_engine(db_uri)
        with engine.connect() as connection:
            data = pd.read_sql_query(query, connection)
        return data
    except Exception as e:
        print(f"An error occurred while loading data from the database: {e}")
        return pd.DataFrame()

def load_data_from_json(file_path):
    """
    Loads data from a JSON file and returns a pandas DataFrame.
    
    Args:
        file_path (str): The path to the JSON file.
    
    Returns:
        pandas.DataFrame: The loaded data as a pandas DataFrame.
    """
    try:
        data = pd.read_json(file_path, lines=True)
        return data
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return pd.DataFrame()
    except pd.errors.EmptyDataError:
        print(f"Error: File {file_path} is empty.")
        return pd.DataFrame()
    except Exception as e:
        print(f"An error occurred while loading the file: {e}")
        return pd.DataFrame()