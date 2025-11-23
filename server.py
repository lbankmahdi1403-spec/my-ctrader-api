from flask import Flask, jsonify, request
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Server is Running!</h1>"

@app.route('/api/chart-data')
def get_data():
    return jsonify({
        "symbol": "XAUUSD",
        "price": 2030.00,
        "status": "ok"
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
  
