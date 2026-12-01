"""Practice B: implement BFS and path reconstruction; presentation is supplied."""

from collections import deque
from practice_data import CENTER
from practice_support import validate_route_request
from show_results import show_route


def reconstruct_path(parents, goal):
    """Return a new start-to-goal route from a valid first-parent chain."""
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parents[current]

    path.reverse()
    return path


def find_center_route(graph, start, goal, blocked=()):
    """Return a permitted fewest-connection route, or None if unreachable."""
    blocked_nodes = set(blocked)
    validate_route_request(graph, start, goal, blocked_nodes)

    if start in blocked_nodes or goal in blocked_nodes:
        return None

    queue = deque([start])
    parents = {start: None}

    while queue: 
        current = queue.popleft()
        if current == goal:
            return reconstruct_path(parents, goal)
        for neighbor in graph[current]:
            if neighbor not in parents and neighbor not in blocked_nodes:
                parents[neighbor] = current
                queue.append(neighbor)
    return None


def main():
    """Show the ordinary route, an alternative route and no available route."""
    show_route("COMMUNITY CENTER - ALL OPEN", find_center_route(CENTER, "Entry", "Studio"))
    show_route("Passage closed", find_center_route(CENTER, "Entry", "Studio", ["Passage"]))
    show_route("Both approaches closed",
               find_center_route(CENTER, "Entry", "Studio", ["Passage", "Hall"]))
    print("This map describes connections, not walking times.")


if __name__ == "__main__":
    main()

