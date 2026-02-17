@echo off
REM Start all dashboard services for Windows

echo Starting E-Commerce Dashboard Services...
echo.

REM Start FastAPI backend in background
echo Starting FastAPI Backend (Port 8000)...
start "FastAPI Backend" cmd /k "cd backend && C:/Users/CHAITHANYA/AppData/Local/Programs/Python/Python314/python.exe main.py"

REM Wait a moment for backend to start
timeout /t 2 /nobreak

REM Start Review Analysis Dashboard
echo Starting Review Analysis Dashboard (Port 8501)...
start "Review Analysis Dashboard" cmd /k "cd dashboard && C:/Users/CHAITHANYA/AppData/Local/Programs/Python/Python314/python.exe -m streamlit run review_dashboard.py"

REM Wait a moment
timeout /t 2 /nobreak

REM Start main Sales Dashboard
echo Starting Sales Dashboard (Port 8502)...
start "Sales Dashboard" cmd /k "cd dashboard && C:/Users/CHAITHANYA/AppData/Local/Programs/Python/Python314/python.exe -m streamlit run app.py --server.port=8502"

echo.
echo ✓ All services started successfully!
echo.
echo 📊 Dashboards available at:
echo    - Sales Dashboard: http://localhost:8502
echo    - Review Analysis: http://localhost:8501
echo    - API Backend: http://localhost:8000
echo.
pause