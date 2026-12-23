"""CSV loading and validation for Lost in the Wild."""

import csv

_LOCATION_FIELDS = ("location_id", "name", "type", "elevation", "risk_level", "supplies")
_TRAIL_FIELDS = ("source", "destination", "distance", "travel_time", "danger_score", "status")
_VALID_STATUSES = ("open", "closed")


def load_locations(filename: str) -> list[dict]:
    """Load location records from CSV.

    Required conversions:
    - elevation -> int
    - risk_level -> int
    - supplies -> list[str], split on ``|``; ``none`` becomes an empty list

    Raise ValueError for a missing required field or duplicate location_id.
    """
    records: list[dict] = []
    seen_ids: set[str] = set()

    with open(filename, newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None:
            raise ValueError("Locations CSV has no header row.")
        missing = [c for c in _LOCATION_FIELDS if c not in reader.fieldnames]
        if missing:
            raise ValueError(f"Locations CSV is missing required columns: {missing}")

        for line_number, row in enumerate(reader, start=2):
            for field in _LOCATION_FIELDS:
                value = row.get(field)
                if value is None or value.strip() == "":
                    raise ValueError(
                        f"Locations row {line_number} is missing required field '{field}'."
                    )
            location_id = row["location_id"].strip()
            if location_id in seen_ids:
                raise ValueError(
                    f"Duplicate location_id '{location_id}' at row {line_number}."
                )
            seen_ids.add(location_id)

            try:
                elevation = int(float(row["elevation"]))
                risk_level = int(float(row["risk_level"]))
            except (TypeError, ValueError) as exc:
                raise ValueError(
                    f"Locations row {line_number} has non-numeric elevation or risk_level: {exc}"
                ) from exc

            supplies_raw = row["supplies"].strip()
            if supplies_raw == "" or supplies_raw.lower() == "none":
                supplies: list[str] = []
            else:
                supplies = [item.strip() for item in supplies_raw.split("|") if item.strip()]

            records.append({
                "location_id": location_id,
                "name": row["name"].strip(),
                "type": row["type"].strip(),
                "elevation": elevation,
                "risk_level": risk_level,
                "supplies": supplies,
            })
    return records


def load_trails(filename: str) -> list[dict]:
    """Load trail records from CSV.

    Required conversions:
    - distance, travel_time, danger_score -> float
    - status -> lowercase string (``open`` or ``closed``)

    Raise ValueError for missing fields, invalid status, or negative weights.
    """
    records: list[dict] = []

    with open(filename, newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None:
            raise ValueError("Trails CSV has no header row.")
        missing = [c for c in _TRAIL_FIELDS if c not in reader.fieldnames]
        if missing:
            raise ValueError(f"Trails CSV is missing required columns: {missing}")

        for line_number, row in enumerate(reader, start=2):
            for field in _TRAIL_FIELDS:
                value = row.get(field)
                if value is None or value.strip() == "":
                    raise ValueError(
                        f"Trails row {line_number} is missing required field '{field}'."
                    )
            source = row["source"].strip()
            destination = row["destination"].strip()
            status = row["status"].strip().lower()
            if status not in _VALID_STATUSES:
                raise ValueError(
                    f"Trails row {line_number} has invalid status '{row['status']}'."
                )
            try:
                distance = float(row["distance"])
                travel_time = float(row["travel_time"])
                danger_score = float(row["danger_score"])
            except (TypeError, ValueError) as exc:
                raise ValueError(
                    f"Trails row {line_number} has non-numeric weight: {exc}"
                ) from exc
            if distance < 0 or travel_time < 0 or danger_score < 0:
                raise ValueError(f"Trails row {line_number} has a negative weight.")

            records.append({
                "source": source,
                "destination": destination,
                "distance": distance,
                "travel_time": travel_time,
                "danger_score": danger_score,
                "status": status,
            })
    return records