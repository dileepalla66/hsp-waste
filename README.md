# 🏥 HSP Waste — Smart Hospital Waste Segregation System

An IoT system that automatically detects and sorts hospital waste (wet cotton, syringes, other) into the correct bins using Arduino sensors and servo motors, with a live web dashboard.

---

## 📁 Project Structure

```
hsp-waste/
├── 1/
│   └── 1.ino          ← Arduino sketch (upload to board)
├── dashboard/
│   └── index.html     ← Web dashboard (open in browser)
├── system.py          ← Python backend (Flask API + Serial reader)
├── requirements.txt   ← Python dependencies
├── run.bat            ← One-click start for Windows
├── run.sh             ← One-click start for Linux/Mac
└── README.md
```

---

## ⚙️ Hardware Required

| Component | Purpose |
|-----------|---------|
| Arduino Uno | Main controller |
| IR Sensor | Detects object presence (Pin 2) |
| Metal/Inductive Sensor | Detects syringe needle (Pin 3) |
| Moisture/Rain Sensor | Detects wet cotton (Pin A3) |
| Servo Motor × 2 | Opens Bin 1 (Pin 9) and Bin 2 (Pin 10) |
| USB Cable | Arduino ↔ PC serial communication |

---

## 🚀 How to Run (when hardware is ready)

### Step 1 — Upload Arduino Sketch
1. Open `1/1.ino` in **Arduino IDE**
2. Connect Arduino via USB
3. Select correct **Board** and **Port** in Tools menu
4. Click **Upload**

### Step 2 — Set COM Port in system.py
Open `system.py` and update line:
```python
COM_PORT = 'COM3'       # Windows example
# COM_PORT = '/dev/ttyUSB0'   # Linux
# COM_PORT = '/dev/ttyACM0'   # Linux (alternate)
# COM_PORT = '/dev/cu.usbmodem...'  # Mac
```
> 💡 **Windows**: Check Device Manager → Ports (COM & LPT) after plugging Arduino  
> 💡 **Linux/Mac**: Run `ls /dev/tty*` before and after plugging to find the port

### Step 3 — Start the Backend

**Windows:**
```
Double-click run.bat
```
**Linux / Mac:**
```bash
bash run.sh
```
**Or manually:**
```bash
pip install -r requirements.txt
python system.py          # Windows
python3 system.py         # Linux/Mac
```

### Step 4 — Open the Dashboard
Open `dashboard/index.html` in any browser.  
The **● ONLINE** badge will turn green when connected to the backend.

---

## 🔍 How Detection Works

```
Object placed → IR Sensor triggers
        ↓
   Moisture high? → Yes → Wet Cotton → Servo 1 opens → Bin 1
        ↓ No
   Metal detected? → Yes → Syringe → Servo 2 opens → Bin 2
        ↓ No
   Other Waste → Bin 3 (manual / gravity)
```

---

## 📡 API Endpoints

| Endpoint | Response |
|----------|----------|
| `GET /data` | `{ object, bin, counts }` |
| `GET /status` | `{ status, port }` |

---

## 🛠 Dependencies

```
pyserial    — Serial communication with Arduino
flask       — Web API server
flask-cors  — Allow dashboard to call API
```
