from fastapi import FastAPI
from app.data_loader import load_pilots, load_drones, load_missions
from app.services.assignment_service import find_best_assignment
from app.rule_engine.reassignment import find_reassignment
from app.services.sync_service import update_pilot_status
from app.rule_engine.pilot_rules import is_pilot_available
from app.rule_engine.drone_rules import is_drone_available

app = FastAPI(title="Skylark Drone Operations Coordinator API")

# Load data at startup
pilots = load_pilots("data/pilot_roster.csv")
drones = load_drones("data/drone_fleet.csv")
missions = load_missions("data/missions.csv")


# Root
@app.get("/")
def root():
    return {"message": "Skylark Drone Coordinator API running"}


# 1. Assign mission
@app.get("/assign/{mission_id}")
def assign_mission(mission_id: str):
    mission = next((m for m in missions if m.id == mission_id), None)

    if not mission:
        return {"error": "Mission not found"}

    assignment = find_best_assignment(pilots, drones, mission)

    if not assignment:
        return {"status": "No safe assignment available"}

    return {
        "mission": mission_id,
        "pilot": assignment["pilot"].name,
        "drone": assignment["drone"].model,
        "cost": assignment["cost"],
    }


# 2. Reassign mission
@app.get("/reassign/{mission_id}")
def reassign_mission(mission_id: str):
    mission = next((m for m in missions if m.id == mission_id), None)

    if not mission:
        return {"error": "Mission not found"}

    reassignment = find_reassignment(pilots, drones, mission)

    if not reassignment:
        return {"status": "No replacement available"}

    return {
        "mission": mission_id,
        "new_pilot": reassignment["pilot"].name,
        "drone": reassignment["drone"].model,
    }


# 3. Update pilot status (Google Sheets sync)
@app.post("/pilot/update")
def update_pilot(pilot_id: str, status: str):
    success = update_pilot_status(pilot_id, status)

    if not success:
        return {"error": "Pilot not found"}

    return {"message": f"Pilot {pilot_id} status updated to {status}"}


# 4. Get available pilots
@app.get("/pilots/available")
def available_pilots():
    available = [p.name for p in pilots if is_pilot_available(p)]
    return {"available_pilots": available}


# 5. Get available drones
@app.get("/drones/available")
def available_drones():
    available = [d.model for d in drones if is_drone_available(d)]
    return {"available_drones": available}
