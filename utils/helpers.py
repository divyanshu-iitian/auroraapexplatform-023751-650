# utils/helpers.py

import os
import json
from typing import Any, Dict, List, Optional

def load_config(file_path: str) -> Dict[str, Any]:
    """Load configuration from a JSON file."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Configuration file not found: {file_path}")
    with open(file_path, 'r') as file:
        config = json.load(file)
    return config

def save_config(data: Dict[str, Any], file_path: str) -> None:
    """Save configuration to a JSON file."""
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=4)

def get_env_variable(name: str, default: Optional[Any] = None) -> Optional[str]:
    """Get an environment variable value."""
    value = os.getenv(name)
    if value is None and default is not None:
        return default
    return value

def validate_data(data: Dict[str, Any], schema: Dict[str, Any]) -> None:
    """Validate data against a schema."""
    for key, value_type in schema.items():
        if key not in data:
            raise KeyError(f"Missing key '{key}' in data")
        if not isinstance(data[key], value_type):
            raise TypeError(f"Key '{key}' in data must be of type {value_type.__name__}, got {type(data[key]).__name__}")