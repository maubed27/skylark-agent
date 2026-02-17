from datetime import timedelta


def is_pilot_available(pilot):
    """
    Pilot must be 'available' to be assigned.
    """
    return pilot.status.lower() == "available"


def has_required_skills(pilot, mission):
    """
    Check if pilot has all required mission skills.
    """
    pilot_skills = set([s.strip().lower() for s in pilot.skills])
    required = set([s.strip().lower() for s in mission.required_skills])

    return required.issubset(pilot_skills)


def calculate_mission_days(mission):
    """
    Total mission duration in days.
    """
    return (mission.end_date - mission.start_date).days + 1


def calculate_pilot_cost(pilot, mission):
    """
    Cost = daily_rate × mission_days
    """
    days = calculate_mission_days(mission)
    return pilot.daily_rate * days


def filter_suitable_pilots(pilots, mission, budget=None):
    """
    Returns list of pilots who:
    - Are available
    - Have required skills
    - (Optional) Fit within mission budget
    """

    suitable = []

    for pilot in pilots:
        if not is_pilot_available(pilot):
            continue

        if not has_required_skills(pilot, mission):
            continue

        cost = calculate_pilot_cost(pilot, mission)

        if budget is not None and cost > budget:
            continue

        suitable.append({
            "pilot": pilot,
            "cost": cost
        })

    return suitable
