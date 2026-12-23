"""Graph traversal and pathfinding algorithms."""

from collections import deque
import heapq

_SUPPORTED_WEIGHTS = ("distance", "travel_time", "danger_score")


def _validate_weight(weight: str) -> None:
    if weight not in _SUPPORTED_WEIGHTS:
        raise ValueError(
            f"Unsupported weight '{weight}'. Use one of {_SUPPORTED_WEIGHTS}."
        )


def _validate_endpoint(graph: dict, vertex: str) -> None:
    if vertex not in graph:
        raise ValueError(f"Vertex '{vertex}' is not in the graph.")


def _reconstruct(predecessor: dict, destination: str) -> list[str]:
    path = []
    node = destination
    while node is not None:
        path.append(node)
        node = predecessor[node]
    path.reverse()
    return path


def dfs(graph: dict, start: str) -> list[str]:
    """Return vertices reachable from ``start`` in DFS visitation order.

    Raise ValueError if ``start`` is not in the graph.
    """
    _validate_endpoint(graph, start)
    visited = set()
    order = []
    stack = [start]

    while stack:
        vertex = stack.pop()
        if vertex in visited:
            continue
        visited.add(vertex)
        order.append(vertex)
        for neighbour in sorted(graph[vertex], reverse=True):
            if neighbour not in visited:
                stack.append(neighbour)

    return order


def bfs_shortest_path(graph: dict, start: str, destination: str) -> list[str]:
    """Return a path with the fewest edges using BFS.

    Return [] when the destination is unreachable. Raise ValueError if either
    endpoint is absent. Use a FIFO queue, not a list as a disguised stack.
    """
    _validate_endpoint(graph, start)
    _validate_endpoint(graph, destination)
    if start == destination:
        return [start]

    queue = deque([start])
    predecessor = {start: None}
    found = False

    while queue:
        vertex = queue.popleft()
        for neighbour in sorted(graph[vertex]):
            if neighbour in predecessor:
                continue
            predecessor[neighbour] = vertex
            if neighbour == destination:
                found = True
                queue.clear()
                break
            queue.append(neighbour)

    if not found:
        return []
    return _reconstruct(predecessor, destination)


def dijkstra(
    graph: dict,
    start: str,
    destination: str,
    weight: str = "distance",
) -> tuple[list[str], float]:
    """Return the minimum-cost path and total cost using Dijkstra.

    ``weight`` must be ``distance``, ``travel_time``, or ``danger_score``.
    Return ([], float("inf")) when unreachable. Raise ValueError for unknown
    endpoints or an unsupported weight. ``heapq`` is permitted.
    """
    _validate_weight(weight)
    _validate_endpoint(graph, start)
    _validate_endpoint(graph, destination)
    if start == destination:
        return [start], 0.0

    distances = {start: 0.0}
    predecessor = {start: None}
    visited = set()
    heap = [(0.0, start)]

    while heap:
        current_dist, vertex = heapq.heappop(heap)
        if vertex in visited:
            continue
        visited.add(vertex)
        if vertex == destination:
            break
        for neighbour, edge in graph[vertex].items():
            if neighbour in visited:
                continue
            candidate = current_dist + float(edge[weight])
            if candidate < distances.get(neighbour, float("inf")):
                distances[neighbour] = candidate
                predecessor[neighbour] = vertex
                heapq.heappush(heap, (candidate, neighbour))

    if destination not in distances:
        return [], float("inf")
    return _reconstruct(predecessor, destination), distances[destination]


def path_cost(graph: dict, path: list[str], weight: str) -> float:
    """Return the sum of ``weight`` along a valid path.

    Return 0.0 for a path containing zero or one vertex. Raise ValueError if a
    consecutive pair is not connected or the weight name is unsupported.
    """
    _validate_weight(weight)
    if len(path) <= 1:
        return 0.0

    total = 0.0
    for i in range(len(path) - 1):
        a, b = path[i], path[i + 1]
        if a not in graph:
            raise ValueError(f"Vertex '{a}' is not in the graph.")
        if b not in graph[a]:
            raise ValueError(f"No edge connects '{a}' and '{b}' in the graph.")
        total += float(graph[a][b][weight])

    return total