 from flask import Flask, jsonify
import threading
import time
import random

app = Flask(__name__)

# -------------------------
# LIVE ENGINE CORE
# -------------------------
class Engine:
    def __init__(self):
        self.data = {}

    def run(self):
        while True:
            self.data = {
                "RPM": random.randint(800, 3500),
                "SPEED": random.randint(0, 120),
                "COOLANT_TEMP": random.randint(70, 110),
                "THROTTLE": random.randint(5, 90)
            }
            time.sleep(1)

engine = Engine()

# -------------------------
# DIAGNOSTICS (FORD STYLE LOGIC)
# -------------------------
def diagnostics():
    alerts = []

    rpm = engine.data.get("RPM", 0)
    temp = engine.data.get("COOLANT_TEMP", 0)
    throttle = engine.data.get("THROTTLE", 0)

    # Idle instability
    if rpm < 850:
        alerts.append("LOW_IDLE_STABILITY")

    # Overheating
    if temp > 105:
        alerts.append("OVERHEATING_RISK")

    # Throttle mismatch (basic anomaly detection)
    if throttle < 10 and rpm > 1500:
        alerts.append("AIR_FUEL_IMBALANCE")

    return alerts

# -------------------------
# API (PHONE DASHBOARD)
# -------------------------
@app.route("/")
def home():
    return "FiestaOS Running - open /live"

@app.route("/live")
def live():
    data = engine.data.copy()
    data["ALERTS"] = diagnostics()
    return jsonify(data)

# -------------------------
# START SYSTEM
# -------------------------
def start_engine():
    engine.run()

threading.Thread(target=start_engine, daemon=True).start()

app.run(host="0.0.0.0", port=8080)
