"""Lost in the Wild - Food Delivery Wars entry point."""

from data_loader import load_locations, load_trails
from graph import build_graph, update_trail_status
from pathfinding import bfs_shortest_path, dfs, dijkstra, path_cost
from searching import binary_search, linear_search
from sorting import sort_records

LOCATIONS_FILE = "locations.csv"
TRAILS_FILE = "trails.csv"


def display_menu() -> None:
    """Display the Food Delivery Wars command menu."""
    print("\n===== Food Delivery Wars: Rider Dispatch System =====")
    print("1. Display locations and trails")
    print("2. Sort locations")
    print("3. Search locations")
    print("4. List reachable locations via DFS")
    print("5. Find BFS route (fewest segments)")
    print("6. Find Dijkstra route (distance / time / danger)")
    print("7. Close or reopen a road and recalculate")
    print("8. Run performance experiment")
    print("9. Exit")


def _load_initial_data():
    try:
        locations = load_locations(LOCATIONS_FILE)
        trails = load_trails(TRAILS_FILE)
    except (FileNotFoundError, ValueError) as exc:
        print(f"[error] {exc}")
        raise SystemExit(1)
    graph = build_graph(locations, trails)
    print(
        f"[info] Loaded {len(locations)} locations and {len(trails)} trails; "
        f"graph has {len(graph)} vertices."
    )
    return locations, trails, graph


def _display_locations(locations):
    print(f"\n--- Locations ({len(locations)}) ---")
    for loc in locations:
        supplies = ", ".join(loc["supplies"]) if loc["supplies"] else "-"
        print(
            f"{loc['location_id']:>6} | {loc['name']:<22} | {loc['type']:<14} | "
            f"elev {loc['elevation']:>5} | risk {loc['risk_level']} | {supplies}"
        )


def _display_trails(trails):
    print(f"\n--- Trails ({len(trails)}) ---")
    for t in trails:
        print(
            f"{t['source']:>6} <-> {t['destination']:<6} | "
            f"dist {t['distance']:>6.2f} | time {t['travel_time']:>6.2f} | "
            f"danger {t['danger_score']:>5.2f} | {t['status']}"
        )


def _choose_key():
    choice = input("Sort by [1] name, [2] elevation, [3] risk_level: ").strip()
    mapping = {"1": "name", "2": "elevation", "3": "risk_level"}
    if choice not in mapping:
        raise ValueError("Invalid key choice.")
    return mapping[choice]


def _choose_algorithm():
    choice = input("Algorithm [1] insertion, [2] merge: ").strip()
    if choice == "1":
        return "insertion"
    if choice == "2":
        return "merge"
    raise ValueError("Invalid algorithm choice.")


def _choose_weight():
    choice = input("Weight [1] distance, [2] travel_time, [3] danger_score: ").strip()
    mapping = {"1": "distance", "2": "travel_time", "3": "danger_score"}
    if choice not in mapping:
        raise ValueError("Invalid weight choice.")
    return mapping[choice]


def _prompt_endpoint(prompt, graph):
    value = input(prompt).strip()
    if value not in graph:
        raise ValueError(f"Unknown location '{value}'.")
    return value


def _summarize_path(graph, path, weight, label):
    if not path:
        print(f"[result] {label}: no route found.")
        return
    cost = path_cost(graph, path, weight)
    print(f"[result] {label}: {' -> '.join(path)} (cost = {cost:.2f})")


def _do_display(locations, trails):
    _display_locations(locations)
    _display_trails(trails)


def _do_sort(locations):
    try:
        key = _choose_key()
        algorithm = _choose_algorithm()
        descending = input("Descending? [y/N]: ").strip().lower() == "y"
        sorted_locations = sort_records(locations, key, algorithm, descending)
    except ValueError as exc:
        print(f"[error] {exc}")
        return
    print(f"\nSorted {len(sorted_locations)} records by '{key}' using {algorithm}.")
    _display_locations(sorted_locations)


def _do_search(locations):
    key_choice = input("Search by [1] location_id, [2] name, [3] risk_level: ").strip()
    mapping = {"1": "location_id", "2": "name", "3": "risk_level"}
    if key_choice not in mapping:
        print("[error] Invalid search key.")
        return
    key = mapping[key_choice]
    raw = input("Target value: ").strip()
    if key == "risk_level":
        try:
            target = int(raw)
        except ValueError:
            print("[error] risk_level target must be an integer.")
            return
    else:
        target = raw

    algorithm = input("Algorithm [1] linear, [2] binary: ").strip()
    if algorithm == "1":
        matches = linear_search(locations, key, target)
        used = "linear"
    elif algorithm == "2":
        print("[notice] Binary search requires data sorted ascending by the same key.")
        ordered = sort_records(locations, key, "merge")
        matches = binary_search(ordered, key, target)
        used = "binary"
    else:
        print("[error] Invalid search algorithm.")
        return

    print(f"[result] {used} search for {key}={target!r}: {len(matches)} match(es)")
    _display_locations(matches)


def _do_dfs(graph):
    try:
        start = _prompt_endpoint("Start location_id for DFS: ", graph)
    except ValueError as exc:
        print(f"[error] {exc}")
        return
    reachable = dfs(graph, start)
    print(f"[result] DFS from {start} visits {len(reachable)} location(s):")
    print("  " + " -> ".join(reachable))


def _do_bfs(graph):
    try:
        start = _prompt_endpoint("Start location_id: ", graph)
        destination = _prompt_endpoint("Destination location_id: ", graph)
    except ValueError as exc:
        print(f"[error] {exc}")
        return
    path = bfs_shortest_path(graph, start, destination)
    _summarize_path(graph, path, "distance", "BFS (fewest segments)")


def _do_dijkstra(graph):
    try:
        start = _prompt_endpoint("Start location_id: ", graph)
        destination = _prompt_endpoint("Destination location_id: ", graph)
        weight = _choose_weight()
    except ValueError as exc:
        print(f"[error] {exc}")
        return
    path, total = dijkstra(graph, start, destination, weight)
    if not path:
        print(f"[result] Dijkstra ({weight}): destination unreachable.")
        return
    print(f"[result] Dijkstra ({weight}): {' -> '.join(path)} (cost = {total:.2f})")


def _do_trail_change(locations, trails, graph):
    action = input("Action [1] close, [2] reopen: ").strip()
    if action not in ("1", "2"):
        print("[error] Invalid action.")
        return
    status = "closed" if action == "1" else "open"
    try:
        source = _prompt_endpoint("Source location_id: ", graph)
        destination = _prompt_endpoint("Destination location_id: ", graph)
    except ValueError as exc:
        print(f"[error] {exc}")
        return

    pre_bfs = bfs_shortest_path(graph, source, destination)
    pre_dijkstra, pre_total = dijkstra(graph, source, destination, "distance")

    if not update_trail_status(trails, source, destination, status):
        print("[result] Trail not found. Nothing changed.")
        return

    print(f"[info] Trail {source} <-> {destination} is now {status}. Rebuilding graph...")
    new_graph = build_graph(locations, trails)

    new_bfs = bfs_shortest_path(new_graph, source, destination)
    new_dijkstra, new_total = dijkstra(new_graph, source, destination, "distance")

    if pre_dijkstra and not new_dijkstra:
        print(f"[change] Previous route {pre_dijkstra} (cost {pre_total:.2f}) is NO LONGER AVAILABLE.")
    elif pre_dijkstra and new_dijkstra and pre_dijkstra != new_dijkstra:
        print(f"[change] Previous route {pre_dijkstra} replaced by {new_dijkstra} (cost {new_total:.2f}).")
    elif pre_dijkstra and new_dijkstra:
        print(f"[change] Route unchanged: {new_dijkstra} (cost {new_total:.2f}).")
    else:
        print("[change] Destination was already unreachable.")

    _summarize_path(new_graph, new_bfs, "distance", "BFS after change")
    return new_graph


def _do_performance_experiment():
    import random
    import time

    from sorting import insertion_sort, merge_sort

    print("\n===== Performance Experiment =====")
    for size in (100, 1000, 10000):
        rng = random.Random(42)
        records = [
            {
                "location_id": f"P{i:06d}",
                "name": f"Site {rng.randint(1, size * 3):06d}",
                "elevation": rng.randint(1, 3000),
                "risk_level": rng.randint(1, 5),
            }
            for i in range(1, size + 1)
        ]

        t0 = time.perf_counter()
        insertion_sort(records, "elevation")
        t_ins = time.perf_counter() - t0

        t0 = time.perf_counter()
        merged = merge_sort(records, "elevation")
        t_mer = time.perf_counter() - t0

        target = records[-1]["elevation"]
        t0 = time.perf_counter()
        linear_search(records, "elevation", target)
        t_lin = time.perf_counter() - t0

        t0 = time.perf_counter()
        binary_search(merged, "elevation", target)
        t_bin = time.perf_counter() - t0

        print(
            f"n={size:>6} | insertion {t_ins:8.4f}s | merge {t_mer:8.4f}s | "
            f"linear {t_lin:8.4f}s | binary {t_bin:8.4f}s"
        )


def main() -> None:
    locations, trails, graph = _load_initial_data()

    while True:
        display_menu()
        try:
            choice = input("Command: ").strip()
        except EOFError:
            print("\n[info] Input stream closed. Exiting.")
            return

        if choice == "1":
            _do_display(locations, trails)
        elif choice == "2":
            _do_sort(locations)
        elif choice == "3":
            _do_search(locations)
        elif choice == "4":
            _do_dfs(graph)
        elif choice == "5":
            _do_bfs(graph)
        elif choice == "6":
            _do_dijkstra(graph)
        elif choice == "7":
            updated = _do_trail_change(locations, trails, graph)
            if updated is not None:
                graph = updated
        elif choice == "8":
            _do_performance_experiment()
        elif choice == "9":
            print("Exiting. Stay safe out there.")
            return
        else:
            print("[error] Unknown command. Choose 1-9.")


if __name__ == "__main__":
    main()