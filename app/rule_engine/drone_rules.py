def is_drone_available(drone):
    """
    Drone must be 'available' to be assigned.
    """
    return drone.status.lower() == "available"


def is_under_maintenance(drone):
    """
    Drone cannot be assigned if in maintenance.
    """
    return drone.status.lower() == "maintenance"


def is_weather_compatible(drone, mission):
    """
    Basic weather logic:
    - Generic drones cannot fly in rain
    - IP43 or higher can fly in rain
    """

    weather = mission.weather.lower()
    rating = drone.weather_rating.lower()

    if weather == "rainy":
        if "ip43" in rating or "rain" in rating:
            return True
        return False

    return True


def has_required_capability(drone, mission):
    """
    Optional capability check.
    If mission requires specific drone skill, match here.
    (Safe even if missions don't specify capabilities)
    """

    if not hasattr(mission, "required_capability"):
        return True

    if not mission.required_capability:
        return True

    drone_caps = set([c.strip().lower() for c in drone.capabilities])
    required = set([c.strip().lower() for c in mission.required_capability])

    return required.issubset(drone_caps)


def filter_suitable_drones(drones, mission):
    """
    Returns list of drones that:
    - Are available
    - Not in maintenance
    - Weather compatible
    - Capability compatible
    """

    suitable = []

    for drone in drones:

        if not is_drone_available(drone):
            continue

        if is_under_maintenance(drone):
            continue

        if not is_weather_compatible(drone, mission):
            continue

        if not has_required_capability(drone, mission):
            continue

        suitable.append(drone)

    return suitable
