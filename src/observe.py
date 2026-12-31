"""Track 5 Day 13 observation logic: read cached JSON, compute readings and alerts."""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load_json(name):
    with open(DATA / name, "r", encoding="utf-8") as f:
        return json.load(f)


# --- Proof 1: Kuwait heat stress (Open-Meteo forecast) ---
def kuwait_series():
    d = load_json("openmeteo_kuwait.json")
    h = d["hourly"]
    rows = []
    for i, t in enumerate(h["time"]):
        rows.append({
            "time": t,
            "temp_c": h["temperature_2m"][i],
            "humidity_pct": h["relative_humidity_2m"][i],
            "wind_kmh": h["wind_speed_10m"][i],
        })
    return rows


def kuwait_peak():
    rows = kuwait_series()
    return max(rows, key=lambda r: r["temp_c"])


def kuwait_alert(threshold=45.0):
    return kuwait_peak()["temp_c"] >= threshold


# --- Proof 2: Bahrain seismic (USGS, 500 km, 7 days) ---
def bahrain_events():
    d = load_json("usgs_bahrain.json")
    return d.get("features", [])


def bahrain_stats():
    ev = bahrain_events()
    mags = [f["properties"].get("mag") for f in ev if f["properties"].get("mag") is not None]
    return {
        "count": len(ev),
        "max_mag": max(mags) if mags else None,
        "records": len(ev),
    }


def bahrain_alert(threshold_mag=4.0, max_km=500.0):
    for f in bahrain_events():
        p = f["properties"]
        mag = p.get("mag")
        if mag is not None and mag >= threshold_mag:
            return True
    return False


# --- Proof 3: Monaco air quality (Open-Meteo Air Quality) ---
def monaco_series():
    d = load_json("openmeteo_monaco_aq.json")
    h = d["hourly"]
    rows = []
    for i, t in enumerate(h["time"]):
        rows.append({
            "time": t,
            "pm2_5": h["pm2_5"][i],
            "pm10": h["pm10"][i],
            "no2": h["nitrogen_dioxide"][i],
        })
    return rows


def monaco_stats():
    rows = monaco_series()
    return {
        "max_pm2_5": max(r["pm2_5"] for r in rows),
        "max_pm10": max(r["pm10"] for r in rows),
        "max_no2": max(r["no2"] for r in rows),
        "records": len(rows),
    }


def monaco_alert(threshold=25.0):
    return monaco_stats()["max_pm2_5"] >= threshold
