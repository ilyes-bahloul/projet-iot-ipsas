from flask import Flask, render_template, jsonify
from database import init_db, get_local_data
from firebase_config import get_firebase_data

app = Flask(__name__)
app.config['SECRET_KEY'] = 'iot-platform-secret-key-2025'

with app.app_context():
    init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/local')
def local_data():
    data = get_local_data()
    return render_template('local.html', data=data)

@app.route('/api/local')
def api_local():
    data = get_local_data()
    return jsonify(data)

@app.route('/firebase')
def firebase_data():
    data = get_firebase_data()
    return render_template('firebase.html', data=data)

@app.route('/api/firebase')
def api_firebase():
    data = get_firebase_data()
    return jsonify(data)

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
