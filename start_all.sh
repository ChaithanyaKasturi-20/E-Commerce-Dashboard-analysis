#!/bin/bash
# Start all dashboard services

echo "Starting E-Commerce Dashboard Services..."

# Start FastAPI backend in background
echo "Starting FastAPI Backend (Port 8000)..."
cd backend
python main.py &
BACKEND_PID=$!

# Start Review Analysis Dashboard in background
echo "Starting Review Analysis Dashboard (Port 8501)..."
cd ../dashboard
python -m streamlit run review_dashboard.py &
DASHBOARD_PID=$!

# Start main Sales Dashboard
echo "Starting Sales Dashboard (Port 8502)..."
python -m streamlit run app.py --server.port=8502 &
MAIN_DASHBOARD_PID=$!

echo ""
echo "✓ All services started successfully!"
echo ""
echo "📊 Dashboards available at:"
echo "  - Sales Dashboard: http://localhost:8502"
echo "  - Review Analysis: http://localhost:8501"
echo "  - API Backend: http://localhost:8000"
echo ""
echo "Process IDs: Backend=$BACKEND_PID, Review=$DASHBOARD_PID, Sales=$MAIN_DASHBOARD_PID"
echo ""
echo "Press Ctrl+C to stop all services"

wait