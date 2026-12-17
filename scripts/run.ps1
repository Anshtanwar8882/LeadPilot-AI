Set-Location "$PSScriptRoot\.."
$python = (Resolve-Path .venv\Scripts\python.exe).Path
Start-Process -FilePath $python -ArgumentList '-m uvicorn api:app --host 127.0.0.1 --port 8000' -WindowStyle Hidden -PassThru
Start-Process -FilePath $python -ArgumentList '-m streamlit run dashboard.py --server.headless true --server.address 127.0.0.1 --server.port 8501 --browser.gatherUsageStats false' -WindowStyle Hidden -PassThru
