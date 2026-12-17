import json
from pathlib import Path

from crm import Event
from workflow import ingest

for n, (key, msg) in enumerate(
    json.loads(Path("data/development_leads.json").read_text()).items()
):
    print(
        ingest(
            Event(
                event_id="demo_" + str(n),
                source="instagram" if n % 2 else "website",
                name=["Mira Shah", "Dev Rao", "Ira Sen", "Avi Roy", "Nina Das"][n],
                email="sample" + str(n) + "@example.com",
                message=msg,
            )
        )["status"]
    )
