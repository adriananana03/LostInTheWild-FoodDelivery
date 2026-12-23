"""Assessed searching algorithms.

Do not use bisect or third-party searching functions.
"""


def _validate_key(records: list[dict], key: str) -> None:
    for index, record in enumerate(records):
        if key not in record:
            raise ValueError(
                f"Record at index {index} is missing required key '{key}'."
            )


def linear_search(records: list[dict], key: str, target) -> list[dict]:
    """Return every record whose value at ``key`` equals ``target``.

    Preserve the order in which matching records appear in the input.
    Return an empty list when there is no match.
    """
    _validate_key(records, key)
    matches = []
    for record in records:
        if record[key] == target:
            matches.append(record)
    return matches


def binary_search(sorted_records: list[dict], key: str, target) -> list[dict]:
    """Return all exact matches from an ascending list using binary search.

    The input is assumed to be sorted in ascending order by ``key``. Once one
    match is found, expand to collect adjacent duplicate keys. Return matches
    in their list order, or an empty list when the target is absent.
    """
    _validate_key(sorted_records, key)
    lo, hi = 0, len(sorted_records) - 1
    found = -1

    while lo <= hi:
        mid = (lo + hi) // 2
        value = sorted_records[mid][key]
        if value == target:
            found = mid
            break
        if value < target:
            lo = mid + 1
        else:
            hi = mid - 1

    if found == -1:
        return []

    left = found
    while left - 1 >= 0 and sorted_records[left - 1][key] == target:
        left -= 1

    right = found
    while right + 1 < len(sorted_records) and sorted_records[right + 1][key] == target:
        right += 1

    return sorted_records[left:right + 1]