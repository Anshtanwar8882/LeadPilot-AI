import socket
import subprocess
import sys
import time
from urllib.request import urlopen


def ready(url):
    try:
        with urlopen(url, timeout=1) as response:
            return response.status == 200
    except OSError:
        return False


def launch(port, check, args):
    url = f"http://127.0.0.1:{port}"
    if not ready(url + check):
        with socket.socket() as sock:
            if sock.connect_ex(("127.0.0.1", port)) == 0:
                sys.exit(f"Port {port} is already in use. Check the existing service.")
        with open(f"server-{port}.log", "a") as log:
            process = subprocess.Popen(
                [sys.executable, "-m", *args.split()],
                stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                creationflags=subprocess.CREATE_NO_WINDOW,
            )
        for _ in range(60):
            if ready(url + check):
                break
            if process.poll() is not None:
                sys.exit(f"Startup failed. See server-{port}.log")
            time.sleep(0.5)
        else:
            sys.exit(f"Startup timed out. See server-{port}.log")
    print("Ready", url + ("/docs" if port == 8000 else "/"))


launch(8000, "/health", "uvicorn api:app --host 127.0.0.1 --port 8000")
launch(8501, "/_stcore/health", "streamlit run dashboard.py --server.headless true --server.address 127.0.0.1 --server.port 8501 --browser.gatherUsageStats false")
