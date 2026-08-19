from flask import Flask, jsonify
import datetime, os

app = Flask(__name__)

@app.route("/status")
def status():
    return jsonify({
        "status": "ok",
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "secret_loaded": os.environ.get("DEMO_SECRET", "not-set") != "not-set"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
