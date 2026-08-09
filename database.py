import sqlite3
import pandas as pd
from datetime import datetime

def init_db():
    conn = sqlite3.connect('safety_logs.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS logs 
                 (id INTEGER PRIMARY KEY, timestamp TEXT, violation_type TEXT, status TEXT)''')
    conn.commit()
    conn.close()

def add_log(violation):
    conn = sqlite3.connect('safety_logs.db')
    c = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO logs (timestamp, violation_type, status) VALUES (?, ?, ?)", 
              (now, violation, "Unresolved"))
    conn.commit()
    conn.close()

def get_logs():
    conn = sqlite3.connect('safety_logs.db')
    df = pd.read_sql_query("SELECT * FROM logs", conn)
    conn.close()
    return df