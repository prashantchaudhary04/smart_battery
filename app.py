from flask import Flask, render_template, jsonify, request
import threading
import time

from battery import Battery
from battery_manager import BatteryManager
from charger import get_charger_by_type
from alert import BatteryAlert
from logger import EventLogger

app = Flask(__name__)

# Core system
manager = BatteryManager()
logger = EventLogger()
manager.logger = logger

# Create one default device
battery = Battery("My Device", 100)
manager.add_battery(battery)

# 🔁 Background auto drain
def auto_drain():
    while True:
        for b in manager.get_all_batteries().values():
            if not b.is_charging:
                b.drain(1)   # drain per minute
        time.sleep(5)        # 5 sec = 1 min (simulation)

threading.Thread(target=auto_drain, daemon=True).start()

# 🌐 Routes
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/status")
def status():
    b = battery
    alert = BatteryAlert.get_alert(b.level, b.is_charging)

    return jsonify({
        "level": b.level,
        "mode": b.usage_type,
        "charging": b.is_charging,
        "power_saving": b.power_saving_mode,
        "health": b.health,
        "alert": alert["message"] if alert else ""
    })

@app.route("/set_mode", methods=["POST"])
def set_mode():
    mode = request.json.get("mode")
    battery.usage_type = mode
    return jsonify(success=True)

@app.route("/charge", methods=["POST"])
def charge():
    state = request.json.get("state")
    if state:
        charger = get_charger_by_type("normal")
        battery.charge(charger, 0.05)
    else:
        battery.disconnect_charger()
    return jsonify(success=True)

if __name__ == "__main__":
    app.run(debug=True)
