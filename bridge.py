from flask import Flask, request
import firebase_admin
from firebase_admin import credentials, db
import os
import json

app = Flask(__name__)

# Firebase init
cred_json = os.environ.get('FIREBASE_CREDENTIALS')
if cred_json:
    cred_dict = json.loads(cred_json)
    cred = credentials.Certificate(cred_dict)
else:
    cred = credentials.Certificate("serviceAccountKey.json")

firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://pfe-israa-default-rtdb.europe-west1.firebasedatabase.app'
})

@app.route('/update', methods=['GET'])
def update():
    data = {
        'frequency':   request.args.get('frequency', 0),
        'current':     request.args.get('current', 0),
        'voltage':     request.args.get('voltage', 0),
        'speed':       request.args.get('speed', 0),
        'temperature': request.args.get('temperature', 0),
        'fault':       request.args.get('fault', 0),
    }
    ref = db.reference('/sensor')
    ref.set(data)
    print(f"Firebase updated: {data}")
    return 'OK', 200

@app.route('/command', methods=['GET'])
def command():
    ref = db.reference('/sensor/command')
    value = ref.get()
    return str(value) if value else 'OFF', 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)