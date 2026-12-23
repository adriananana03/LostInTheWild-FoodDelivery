"""Graph construction and trail-status operations."""

_REQUIRED_TRAIL_FIELDS = (
    "source",
    "destination",
    "distance",
    "travel_time",
    "danger_score",
    "status",
)
_VALID_STATUSES = ("open", "closed")


def build_graph(locations: list[dict], trails: list[dict]) -> dict:
    """Build an undirected adjacency-list graph from open trails only.

    Required representation::

        {
            "L01": {
                "L02": {
                    "distance": 2.4,
                    "travel_time": 35.0,
                    "danger_score": 1.0,
                }
            }
        }

    Every location must appear as a vertex, including isolated locations.
    Raise ValueError if a trail references an unknown location.
    """
    graph: dict = {}
    for location in locations:
        if "location_id" not in location:
            raise ValueError("Location record is missing 'location_id'.")
        graph[location["location_id"]] = {}

    for trail in trails:
        for field in _REQUIRED_TRAIL_FIELDS:
            if field not in trail:
                raise ValueError(f"Trail record is missing required field '{field}'.")

        source = trail["source"]
        destination = trail["destination"]

        if source not in graph:
            raise ValueError(f"Trail references unknown source location '{source}'.")
        if destination not in graph:
            raise ValueError(
                f"Trail references unknown destination location '{destination}'."
            )

        if trail["status"].strip().lower() != "open":
            continue

        edge = {
            "distance": float(trail["distance"]),
            "travel_time": float(trail["travel_time"]),
            "danger_score": float(trail["danger_score"]),
        }
        graph[source][destination] = dict(edge)
        graph[destination][source] = dict(edge)

    return graph


def update_trail_status(
    trails: list[dict], source: str, destination: str, status: str
) -> bool:
    """Set an undirected trail to ``open`` or ``closed``.

    Mutate the matching trail record and return True. Return False if the trail
    does not exist. Raise ValueError for any other status.
    """
    normalized = status.strip().lower()
    if normalized not in _VALID_STATUSES:
        raise ValueError(f"Invalid status '{status}'. Use 'open' or 'closed'.")

    for trail in trails:
        a = trail.get("source")
        b = trail.get("destination")
        if (a == source and b == destination) or (a == destination and b == source):
            trail["status"] = normalized
            return True

    return False