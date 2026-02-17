from app.services.assignment_service import find_best_assignment


def find_reassignment(pilots, drones, mission,
                      unavailable_pilot_id=None,
                      unavailable_drone_id=None,
                      pilot_assignments_map=None,
                      drone_assignments_map=None):
    """
    Finds replacement pilot/drone when original becomes unavailable.
    """

    filtered_pilots = [
        p for p in pilots if p.id != unavailable_pilot_id
    ]

    filtered_drones = [
        d for d in drones if d.id != unavailable_drone_id
    ]

    reassignment = find_best_assignment(
        filtered_pilots,
        filtered_drones,
        mission,
        pilot_assignments_map,
        drone_assignments_map
    )

    return reassignment
