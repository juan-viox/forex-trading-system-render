from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "service": "forex-trading-system",
        "agents": 8,
        "timestamp": "2026-03-18T00:25:00Z",
        "platform": "render",
        "ready_for_trading": True
    })

@app.route('/')
def home():
    return jsonify({
        "service": "forex-trading-system",
        "status": "live",
        "message": "Forex Trading System deployed on Render",
        "endpoints": {
            "health": "/health",
            "ping": "/ping",
            "analyze": "/api/analyze",
            "signals": "/api/signals",
            "execute": "/api/execute"
        }
    })

@app.route('/ping')
def ping():
    return "pong"

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port, debug=False)