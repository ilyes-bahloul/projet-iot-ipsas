import pyrebase
import os
import datetime
import json
import random

FIREBASE_CONFIG = {
    "authDomain": "iot-ipsas-941c2.firebaseapp.com",
    "databaseURL": "https://iot-ipsas-941c2-default-rtdb.firebaseio.com",
    "projectId": "iot-ipsas-941c2",
    "storageBucket": "iot-ipsas-941c2.appspot.com",
    "messagingSenderId": "123456789",
    "appId": "1:123456789:web:abcdef"
}

firebase_initialized = False
firebase_db = None

def init_firebase():
    global firebase_initialized, firebase_db
    
    if firebase_initialized:
        return firebase_db
    
    try:
        config_path = 'firebase-config.json'
        
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                config = json.load(f)
        else:
            config = FIREBASE_CONFIG
        
        firebase = pyrebase.initialize_app(config)
        firebase_db = firebase.database()
        firebase_initialized = True
        return firebase_db
    except Exception:
        firebase_initialized = False
        return None

def get_firebase_data():
    db = init_firebase()
    
    if db is None:
        return get_simulated_firebase_data()
    
    try:
        sensor_data = db.child("sensor_data").get()
        data = []
        
        if sensor_data.val() is None:
            return get_simulated_firebase_data()
        
        firebase_data = sensor_data.val()
        
        if isinstance(firebase_data, dict):
            for key, value in firebase_data.items():
                if isinstance(value, dict):
                    value['id'] = key
                    data.append(value)
        elif isinstance(firebase_data, list):
            for i, value in enumerate(firebase_data):
                if isinstance(value, dict):
                    value['id'] = f'item_{i}'
                    data.append(value)
        
        if data:
            data.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
            data = data[:24]
        
        if not data:
            return get_simulated_firebase_data()
        
        return data
    except Exception:
        return get_simulated_firebase_data()

def get_simulated_firebase_data():
    data = []
    base_time = datetime.datetime.now() - datetime.timedelta(hours=24)
    
    for i in range(24):
        timestamp = base_time + datetime.timedelta(hours=i)
        data.append({
            'id': f'firebase_{i}',
            'timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S'),
            'temperature': round(20 + random.uniform(-3, 4), 1),
            'gas_detected': random.choice([False, False, False, True]),
            'flame_detected': random.choice([False, False, False, False, True]),
            'obstacle_detected': random.choice([False, False, True]),
            'humidity': round(45 + random.uniform(-12, 18), 1),
            'light_level': round(random.uniform(0, 100), 1),
            'source': 'Firebase (simulé)'
        })
    
    return data
