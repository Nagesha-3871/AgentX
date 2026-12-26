import sqlite3
import json
from datetime import datetime

DB_NAME = "agentx_traces.db"

def safe_serialize(obj):
    """Helper to convert any Python object to a JSON-safe format."""
    if isinstance(obj, (datetime,)):
        return obj.isoformat()
    if hasattr(obj, '__dict__'):
        return str(obj)
    return str(obj)

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS traces (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_id TEXT,
            step_name TEXT,
            input_data TEXT,
            output_data TEXT,
            start_time REAL,
            end_time REAL,
            duration REAL,
            status TEXT,
            error_message TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_trace(run_id, step_name, input_data, output_data, start_time, end_time, status, error_message=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Force conversion to JSON string using our safe serializer
    try:
        input_json = json.dumps(input_data, default=safe_serialize)
    except:
        input_json = json.dumps(str(input_data))
        
    try:
        output_json = json.dumps(output_data, default=safe_serialize)
    except:
        output_json = json.dumps(str(output_data))

    duration = end_time - start_time

    cursor.execute('''
        INSERT INTO traces (run_id, step_name, input_data, output_data, start_time, end_time, duration, status, error_message)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (run_id, step_name, input_json, output_json, start_time, end_time, duration, status, error_message))
    
    conn.commit()
    conn.close()