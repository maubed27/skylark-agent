import pandas as pd
from datetime import datetime
from app.models import Pilot, Drone, Mission


def safe_split(value):
    if pd.isna(value) or value == "":
        return []
    return [v.strip().lower() for v in str(value).split(",")]


def load_pilots(path: str):
    df = pd.read_csv(path)
    pilots = []

    for _, row in df.iterrows():
        pilots.append(
            Pilot(
                id=str(row.get("id", row.get("pilot_id", ""))),
                name=str(row.get("name", "")),
                skills=safe_split(row.get("skills")),
                certifications=safe_split(row.get("certifications")),
                location=str(row.get("location", "")).lower(),
                status=str(row.get("status", "available")).lower(),
                daily_rate=float(row.get("daily_rate", row.get("cost_per_day", 0))),
            )
        )

    return pilots


def load_drones(path: str):
    df = pd.read_csv(path)
    drones = []

    for _, row in df.iterrows():
        drones.append(
            Drone(
                id=str(row.get("drone_id", row.get("id", ""))),
                model=str(row.get("model", "")),
                capabilities=safe_split(row.get("capabilities")),
                weather_rating=str(row.get("weather_rating", row.get("weather_resistance", "generic"))).lower(),
                location=str(row.get("location", "")).lower(),
                status=str(row.get("status", "available")).lower(),
                maintenance_due=str(row.get("maintenance_due", "")),
            )
        )

    return drones


def parse_date_safe(value):
    if pd.isna(value) or value == "":
        return None
    return datetime.strptime(str(value), "%Y-%m-%d").date()


def load_missions(path: str):
    df = pd.read_csv(path)
    missions = []

    for _, row in df.iterrows():
        start = parse_date_safe(row.get("start_date"))
        end = parse_date_safe(row.get("end_date"))

        if not start or not end:
            continue

        missions.append(
            Mission(
                id=str(row.get("project_id", row.get("mission_id", ""))),
                location=str(row.get("location", "")).lower(),
                required_skills=safe_split(row.get("required_skills")),
                start_date=start,
                end_date=end,
                weather=str(row.get("weather", "clear")).lower(),
                budget=float(row.get("budget", 0)),
                priority=str(row.get("priority", "medium")).lower(),
            )
        )

    return missions
