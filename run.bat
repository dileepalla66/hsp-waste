@echo off
echo Starting HSP Waste System...
echo.
echo Make sure Arduino is connected and COM_PORT in system.py is correct.
echo Then open dashboard/index.html in your browser.
echo.
pip install -r requirements.txt
python system.py
pause
