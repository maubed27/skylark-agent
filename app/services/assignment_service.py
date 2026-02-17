from app.rule_engine.pilot_rules import filter_suitable_pilots, calculate_pilot_cost
from app.rule_engine.drone_rules import filter_suitable_drones
from app.rule_engine.conflict_checker import run_all_conflict_checks


def find_best_assignment(pilots, drones, mission,
                         pilot_assignments_map=None,
                         drone_assignments_map=None):
    """
    Returns best valid (pilot, drone) pair OR None if no safe assignment exists.
    """

    if pilot_assignments_map is None:
        pilot_assignments_map = {}

    if drone_assignments_map is None:
        drone_assignments_map = {}

    suitable_pilots = filter_suitable_pilots(pilots, mission)
    suitable_drones = filter_suitable_drones(drones, mission)

    best_option = None

    for p in suitable_pilots:
        pilot = p["pilot"]
        cost = p["cost"]

        for drone in suitable_drones:

            pilot_existing = pilot_assignments_map.get(pilot.id, [])
            drone_existing = drone_assignments_map.get(drone.id, [])

            issues = run_all_conflict_checks(
                pilot,
                drone,
                mission,
                cost,
                pilot_existing,
                drone_existing
            )

            if not issues:
                best_option = {
                    "pilot": pilot,
                    "drone": drone,
                    "cost": cost
                }
                return best_option

    return None
