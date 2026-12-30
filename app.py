import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/health")
def health():
    return jsonify(status="ok", service="DIVINE V12", broker_connected=False, trading_enabled=False)

@app.get("/api/divine/radar")
def radar():
    return jsonify(error="Angel One market-data integration not configured", broker_connected=False), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "10000")))
