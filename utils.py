import os
import json
import pandas as pd

def ensure_data_directory():
    """Create data directory if it doesn't exist"""
    if not os.path.exists("data"):
        os.makedirs("data")

def load_user_behavior_dataset():
    """Load the user behavior dataset"""
    try:
        dataset_path = "data/user_behavior_dataset.csv"
        if os.path.exists(dataset_path):
            return pd.read_csv(dataset_path)
        else:
            print(f"Dataset not found at {dataset_path}")
            return None
    except Exception as e:
        print(f"Error loading dataset: {e}")
        return None

def save_user_data(user_data):
    """Save user data to JSON file"""
    ensure_data_directory()
    
    try:
        with open("data/user_data.json", "w") as f:
            json.dump(user_data, f)
        return True
    except Exception as e:
        print(f"Error saving user data: {e}")
        return False

def load_user_data():
    """Load user data from JSON file"""
    try:
        if os.path.exists("data/user_data.json"):
            with open("data/user_data.json", "r") as f:
                return json.load(f)
    except Exception as e:
        print(f"Error loading user data: {e}")
    
    return None