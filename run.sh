#!/bin/bash
echo "Starting HSP Waste System..."
echo "Make sure Arduino is connected."
echo "Check COM_PORT in system.py (use /dev/ttyUSB0 or /dev/ttyACM0 on Linux/Mac)"
echo ""
pip install -r requirements.txt
python3 system.py
