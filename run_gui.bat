@echo off
echo Dijkstra's Shortest Path Algorithm - GUI Application
echo ====================================================
echo.
echo Checking dependencies...
py -c "import tkinter, networkx, matplotlib; print('All dependencies OK!')"
if errorlevel 1 (
    echo Installing missing dependencies...
    py -m pip install -r requirements.txt
)
echo.
echo Launching GUI application...
py run_gui_app.py
pause