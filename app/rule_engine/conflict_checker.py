from datetime import datetime


def dates_overlap(start1, end1, start2, end2):
    """
    Returns True if date ranges overlap.
    """
    return start1 <= end2 and end1 >= start2


def check_pilot_double_booking(pilot, mission, existing_assignments):
    """
    Detect if pilot already assigned to overlapping mission.
    existing_assignments = list of missions assigned to this pilot
    """

    for m in existing_assignments:
        if dates_overlap(m.start_date, m.end_date, mission.start_date, mission.end_date):
            return True, f"Pilot {pilot.name} already booked for mission {m.id}"

    return False, None


def check_drone_double_booking(drone, mission, existing_assignments):
    """
    Detect if drone already assigned to overlapping mission.
    """

    for m in existing_assignments:
        if dates_overlap(m.start_date, m.end_date, mission.start_date, mission.end_date):
            return True, f"Drone {drone.model} already booked for mission {m.id}"

    return False, None


def check_skill_mismatch(pilot, mission):
    pilot_skills = set([s.strip().lower() for s in pilot.skills])
    required = set([s.strip().lower() for s in mission.required_skills])

    if not required.issubset(pilot_skills):
        return True, "Pilot lacks required mission skills"

    return False, None


def check_budget_overrun(pilot_cost, mission):
    if mission.budget and pilot_cost > mission.budget:
        return True, "Pilot cost exceeds mission budget"
    return False, None


def check_weather_risk(drone, mission):
    if mission.weather.lower() == "rainy":
        rating = drone.weather_rating.lower()
        if "ip43" not in rating and "rain" not in rating:
            return True, "Drone not rated for rainy weather"
    return False, None


def check_maintenance_conflict(drone):
    if drone.status.lower() == "maintenance":
        return True, "Drone currently under maintenance"
    return False, None


def check_location_mismatch(pilot, drone, mission):
    if pilot.location != mission.location:
        return True, "Pilot located in different city than mission"

    if drone.location != mission.location:
        return True, "Drone located in different city than mission"

    return False, None


def run_all_conflict_checks(pilot, drone, mission, pilot_cost,
                            pilot_assignments=[], drone_assignments=[]):
    """
    Runs all conflict checks and returns list of detected issues.
    """

    issues = []

    checks = [
        check_pilot_double_booking(pilot, mission, pilot_assignments),
        check_drone_double_booking(drone, mission, drone_assignments),
        check_skill_mismatch(pilot, mission),
        check_budget_overrun(pilot_cost, mission),
        check_weather_risk(drone, mission),
        check_maintenance_conflict(drone),
        check_location_mismatch(pilot, drone, mission),
    ]

    for conflict, message in checks:
        if conflict:
            issues.append(message)

    return issues
