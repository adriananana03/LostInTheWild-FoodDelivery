"""Assessed sorting algorithms.

The use of sorted() or list.sort() is prohibited inside this module.
"""


def _validate_key(records: list[dict], key: str) -> None:
    for index, record in enumerate(records):
        if key not in record:
            raise ValueError(
                f"Record at index {index} is missing required key '{key}'."
            )


def insertion_sort(records: list[dict], key: str, descending: bool = False) -> list[dict]:
    """Return a new list sorted by ``key`` using insertion sort.

    The input list must not be modified. Equal-key records must retain their
    original relative order.
    """
    _validate_key(records, key)
    result = list(records)

    for i in range(1, len(result)):
        current = result[i]
        current_value = current[key]
        j = i - 1

        # Strict comparison keeps equal-key records in their original order.
        while j >= 0:
            left_value = result[j][key]
            should_shift = (
                left_value < current_value if descending else left_value > current_value
            )
            if not should_shift:
                break
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


def merge_sort(records: list[dict], key: str, descending: bool = False) -> list[dict]:
    """Return a new list sorted by ``key`` using merge sort.

    The input list must not be modified. Equal-key records must retain their
    original relative order.
    """
    _validate_key(records, key)
    result = list(records)
    _merge_sort_range(result, 0, len(result), key, descending)
    return result


def _merge_sort_range(items, lo: int, hi: int, key: str, descending: bool) -> None:
    if hi - lo <= 1:
        return

    mid = (lo + hi) // 2
    _merge_sort_range(items, lo, mid, key, descending)
    _merge_sort_range(items, mid, hi, key, descending)
    _merge(items, lo, mid, hi, key, descending)


def _merge(items, lo: int, mid: int, hi: int, key: str, descending: bool) -> None:
    left = items[lo:mid]
    right = items[mid:hi]

    i = j = 0
    k = lo

    while i < len(left) and j < len(right):
        left_val = left[i][key]
        right_val = right[j][key]

        # <= / >= keeps equal-key records in original order (stable merge).
        take_left = left_val >= right_val if descending else left_val <= right_val
        if take_left:
            items[k] = left[i]
            i += 1
        else:
            items[k] = right[j]
            j += 1
        k += 1

    while i < len(left):
        items[k] = left[i]
        i += 1
        k += 1

    while j < len(right):
        items[k] = right[j]
        j += 1
        k += 1


def sort_records(
    records: list[dict],
    key: str,
    algorithm: str,
    descending: bool = False,
) -> list[dict]:
    """Dispatch to ``insertion`` or ``merge`` sorting.

    Raise ValueError for an unsupported algorithm or missing key.
    """
    normalized = algorithm.strip().lower()
    if normalized == "insertion":
        return insertion_sort(records, key, descending)
    if normalized == "merge":
        return merge_sort(records, key, descending)
    raise ValueError(
        f"Unsupported sorting algorithm '{algorithm}'. "
        "Use 'insertion' or 'merge'."
    )