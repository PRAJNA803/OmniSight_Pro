import sqlite3
import pandas as pd
from datetime import datetime
from ultralytics import YOLO

# Load Model once to save memory
model = YOLO('yolov8n.pt')

def init_db():
    conn = sqlite3.connect('factory_data.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS alerts 
                 (id INTEGER PRIMARY KEY, time TEXT, issue TEXT, count INTEGER)''')
    conn.commit()
    conn.close()

def run_detection(frame):
    results = model(frame)
    annotated = results[0].plot()
    # Count people (Class 0 in YOLO)
    count = len([box for box in results[0].boxes.cls if int(box) == 0])
    return annotated, count

def save_alert(issue, count):
    conn = sqlite3.connect('factory_data.db')
    c = conn.cursor()
    now = datetime.now().strftime("%H:%M:%S | %Y-%m-%d")
    c.execute("INSERT INTO alerts (time, issue, count) VALUES (?, ?, ?)", (now, issue, count))
    conn.commit()
    conn.close()