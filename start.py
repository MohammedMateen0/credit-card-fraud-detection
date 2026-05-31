import subprocess

subprocess.Popen([
    "uvicorn",
    "app:app",
    "--host",
    "0.0.0.0",
    "--port",
    "8000"
])

subprocess.run([
    "streamlit",
    "run",
    "streamlit_app.py",
    "--server.address=0.0.0.0",
    "--server.port=8501"
])