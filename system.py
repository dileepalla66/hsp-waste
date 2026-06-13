import threading
import time
import random
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ── Set DEMO_MODE = False when real Arduino is connected ──
DEMO_MODE = True
COM_PORT  = 'COM3'
BAUD_RATE = 9600

detected_object = "Waiting"
bin_result       = "Waiting"
counts = {"cotton": 0, "syringe": 0, "other": 0}

# ── DEMO: simulate detections every few seconds ───────────
def demo_simulation():
    global detected_object, bin_result
    events = [
        ("Wet Cotton", "Bin 1 - Cotton",  "cotton"),
        ("Syringe",    "Bin 2 - Syringe", "syringe"),
        ("Other Waste","Bin 3 - Other",   "other"),
    ]
    time.sleep(2)  # brief pause on startup
    while True:
        obj_label, bin_label, key = random.choice(events)
        detected_object = obj_label
        bin_result       = bin_label
        counts[key]     += 1
        print(f"[DEMO] Detected: {obj_label} → {bin_label}")
        time.sleep(random.uniform(3, 6))

# ── REAL: read from Arduino serial ────────────────────────
def real_system():
    import serial, serial.tools.list_ports, sys
    global detected_object, bin_result
    try:
        arduino = serial.Serial(COM_PORT, BAUD_RATE, timeout=1)
        print(f"[OK] Arduino connected on {COM_PORT}")
    except serial.SerialException as e:
        print(f"[ERROR] Could not connect to {COM_PORT}: {e}")
        print("[INFO] Available ports:")
        for p in serial.tools.list_ports.comports():
            print(f"        {p.device}  —  {p.description}")
        sys.exit(1)

    while True:
        try:
            if arduino.in_waiting:
                line = arduino.readline().decode(errors='ignore').strip()
                if not line:
                    continue
                print(f"[Arduino] {line}")
                if "Wet Cotton" in line:
                    detected_object = "Wet Cotton";  bin_result = "Bin 1 - Cotton";  counts["cotton"]  += 1
                elif "Syringe" in line:
                    detected_object = "Syringe";     bin_result = "Bin 2 - Syringe"; counts["syringe"] += 1
                elif "Other Waste" in line:
                    detected_object = "Other Waste"; bin_result = "Bin 3 - Other";   counts["other"]   += 1
        except Exception as e:
            print(f"[ERROR] {e}"); break

# ── API ───────────────────────────────────────────────────
@app.route('/data')
def data():
    return jsonify({"object": detected_object, "bin": bin_result, "counts": counts})

@app.route('/status')
def status():
    return jsonify({"status": "running", "mode": "demo" if DEMO_MODE else "live", "port": COM_PORT})

# ── Start ─────────────────────────────────────────────────
if __name__ == '__main__':
    mode = "DEMO" if DEMO_MODE else "LIVE"
    print(f"[HSP Waste] Starting in {mode} mode...")
    target = demo_simulation if DEMO_MODE else real_system
    threading.Thread(target=target, daemon=True).start()
    print("[INFO] Open dashboard/index.html in your browser")
    print("[INFO] API → http://127.0.0.1:5000/data")
    app.run(port=5000, debug=False)
