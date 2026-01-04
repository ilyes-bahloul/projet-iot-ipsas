import sqlite3
import datetime
import random

DB_NAME = 'iot_local.db'

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sensor_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            temperature REAL,
            gas_detected INTEGER,
            flame_detected INTEGER,
            obstacle_detected INTEGER,
            humidity REAL,
            light_level REAL
        )
    ''')
    
    cursor.execute('SELECT COUNT(*) FROM sensor_data')
    count = cursor.fetchone()[0]
    
    if count == 0:
        base_time = datetime.datetime.now() - datetime.timedelta(hours=24)
        
        for i in range(24):
            timestamp = base_time + datetime.timedelta(hours=i)
            temperature = round(18 + random.uniform(-2, 5), 1)
            gas_detected = random.choice([0, 0, 0, 1])
            flame_detected = random.choice([0, 0, 0, 0, 1])
            obstacle_detected = random.choice([0, 0, 1])
            humidity = round(40 + random.uniform(-10, 20), 1)
            light_level = round(random.uniform(0, 100), 1)
            
            cursor.execute('''
                INSERT INTO sensor_data 
                (timestamp, temperature, gas_detected, flame_detected, obstacle_detected, humidity, light_level)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (timestamp.strftime('%Y-%m-%d %H:%M:%S'), temperature, gas_detected, 
                  flame_detected, obstacle_detected, humidity, light_level))
    
    conn.commit()
    conn.close()

def get_local_data():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT * FROM sensor_data 
        ORDER BY timestamp DESC
    ''')
    
    rows = cursor.fetchall()
    conn.close()
    
    data = []
    for row in rows:
        data.append({
            'id': row['id'],
            'timestamp': row['timestamp'],
            'temperature': row['temperature'],
            'gas_detected': bool(row['gas_detected']),
            'flame_detected': bool(row['flame_detected']),
            'obstacle_detected': bool(row['obstacle_detected']),
            'humidity': row['humidity'],
            'light_level': row['light_level']
        })
    
    return data
