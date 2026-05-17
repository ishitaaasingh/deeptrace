import subprocess
import time
import sys
import os
import webbrowser

def start_deeptrace():
    root_dir = os.path.dirname(os.path.abspath(__file__))
    backend_dir = os.path.join(root_dir, "backend")

    print("==================================================================")
    print("                      DEEPTRACE AI CORE                           ")
    print("        Real-Time Multimodal Deepfake Detection System            ")
    print("==================================================================")
    print("Created by Ishita Singh & P. Bhavani")
    print("Initializing final year presentation node...")

    # 1. Dependency checks
    try:
        import fastapi
        import uvicorn
        import cv2
        import numpy
    except ImportError as e:
        missing_lib = str(e).split("'")[-2] if "'" in str(e) else str(e)
        print(f"\n[!] Warning: Missing dependency '{missing_lib}'.")
        print("[!] Attempting to automatically install dependencies from requirements.txt...")
        try:
            req_path = os.path.join(root_dir, "requirements.txt")
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", req_path])
            print("[+] Dependency installation complete!")
        except Exception as install_err:
            print(f"[-] Installation failed: {install_err}")
            print("Please run: pip install fastapi uvicorn opencv-python numpy scipy websockets python-multipart")
            sys.exit(1)

    # 2. Launching backend API Gateway
    print("\n[+] Launching FastAPI AI Gateway on http://127.0.0.1:8080...")
    # Add backend directory to Python path to prevent relative package import failures
    env = os.environ.copy()
    env["PYTHONPATH"] = backend_dir + os.path.pathsep + env.get("PYTHONPATH", "")
    
    server_process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", "8080"],
        cwd=backend_dir,
        env=env
    )

    # 3. Allow server 1.5 seconds to initialize standard listeners
    time.sleep(1.5)

    # 4. Launching Default Browser Tab (Module 8 Display Portal)
    portal_url = "http://127.0.0.1:8080"
    print(f"\n[+] Directing browser connection to platform portal: {portal_url}")
    webbrowser.open(portal_url)

    print("\n==================================================================")
    print("  DeepTrace is ONLINE!")
    print(f"  - Security API Endpoint : {portal_url}/docs")
    print(f"  - Active Threat Portal  : {portal_url}")
    print("  Press Ctrl+C inside this terminal window to terminate all nodes.")
    print("==================================================================")

    try:
        while True:
            # Let services run until exit signal
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[-] Shutting down all DeepTrace AI pipeline cores gracefully...")
        server_process.terminate()
        server_process.wait()
        print("[+] DeepTrace Platform offline.")

if __name__ == "__main__":
    start_deeptrace()
