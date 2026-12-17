from fastapi import FastAPI, HTTPException

from crm import Event
from workflow import ingest

app = FastAPI(title="LeadPilot AI • Simulation")


@app.post("/webhook")
def webhook(event: Event):
    try:
        return ingest(event)
    except ValueError as e:
        raise HTTPException(409, str(e))


@app.get("/health")
def health():
    return {"status": "ready"}
