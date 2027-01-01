from datetime import datetime, timedelta, timezone

import httpx
from fastapi import FastAPI, HTTPException

__version__ = "0.1.0"

SENSEBOX_IDS = [
    "5eba5fbad46fb8001b799786",
    "5c21ff8f919bf8001adf2488",
    "5ade1acf223bd80019a1011c",
]

app = FastAPI()


@app.get("/version")
def version():
    return {"version": __version__}


def fresh_temperature(box_id):
    url = f"https://api.opensensemap.org/boxes/{box_id}"
    response = httpx.get(url, timeout=10)
    response.raise_for_status()
    for sensor in response.json()["sensors"]:
        if sensor["title"] not in ("Temperatur", "Temperature"):
            continue
        measurement = sensor.get("lastMeasurement")
        if not measurement:
            return None
        created_at = datetime.fromisoformat(
            measurement["createdAt"].replace("Z", "+00:00")
        )
        if datetime.now(timezone.utc) - created_at > timedelta(hours=1):
            return None
        return float(measurement["value"])
    return None


@app.get("/temperature")
def temperature():
    values = []
    for box_id in SENSEBOX_IDS:
        try:
            value = fresh_temperature(box_id)
        except httpx.HTTPError:
            value = None
        if value is not None:
            values.append(value)
    if not values:
        raise HTTPException(status_code=503, detail="No fresh temperature data")
    return {
        "temperature": round(sum(values) / len(values), 2),
        "unit": "°C",
        "sensors": len(values),
    }
