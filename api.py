from contextlib import closing

from fastapi import FastAPI, HTTPException, Security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

import access
from crm import Event, db
from workflow import ingest

app = FastAPI(title="LeadPilot AI • Simulation")
bearer = HTTPBearer(auto_error=False)


@app.post("/webhook")
def webhook(
    event: Event, credentials: HTTPAuthorizationCredentials | None = Security(bearer)
):
    with closing(db()) as c:
        access.init(c)
        if not credentials or not access.valid_key(c, credentials.credentials):
            raise HTTPException(
                401,
                "Valid webhook key required",
                headers={"WWW-Authenticate": "Bearer"},
            )
    try:
        result = ingest(event)
        return {"accepted": True, "replay": bool(result.get("replay"))}
    except ValueError as e:
        raise HTTPException(409, str(e))


@app.get("/health")
def health():
    return {"status": "ready"}
