"""
Startup script for the E-Commerce Review Analysis Platform
"""
import subprocess
import sys
import time
import webbrowser
from pathlib import Path

def start_backend():
    """Start FastAPI backend"""
    print("🚀 Starting FastAPI Backend...")
    backend_process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "backend.api:app", "--host", "0.0.0.0", "--port", "8000"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    print("✅ Backend started on http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/docs")
    return backend_process

def start_frontend():
    """Start frontend server"""
    print("\n🎨 Starting Frontend Server...")
    frontend_dir = Path(__file__).parent / "frontend"
    frontend_process = subprocess.Popen(
        [sys.executable, "-m", "http.server", "8080", "--directory", str(frontend_dir)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    print("✅ Frontend started on http://localhost:8080")
    return frontend_process

def main():
    """Main startup function"""
    print("=" * 60)
    print("🎯 E-Commerce Review Analysis Platform v2.0")
    print("=" * 60)
    
    try:
        # Start backend
        backend_proc = start_backend()
        time.sleep(2)  # Wait for backend to start
        
        # Start frontend
        frontend_proc = start_frontend()
        time.sleep(1)
        
        print("\n" + "=" * 60)
        print("✨ Platform is ready!")
        print("=" * 60)
        print("\n📱 Access the application:")
        print("   Frontend: http://localhost:8080")
        print("   API: http://localhost:8000")
        print("   API Docs: http://localhost:8000/docs")
        print("\n💡 Press Ctrl+C to stop the servers")
        print("-" * 60 + "\n")
        
        # Try to open browser
        try:
            webbrowser.open("http://localhost:8080")
            print("🌐 Opening browser...\n")
        except:
            pass
        
        # Keep processes running
        backend_proc.wait()
        
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down...")
        backend_proc.terminate()
        frontend_proc.terminate()
        print("✅ Servers stopped")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
