"""Part 1 support-function shells; practice implementations may be reused."""

from math import isfinite


def tags_for(resource):
    """Return distinct tags; missing or None tags mean an empty set."""
    tags = resource.get("tags")
   
    if tags is None:
        return set()

    return set(tags)


def validate_weights(weights):
    """Reject nonnumeric, Boolean, negative or nonfinite weights with ValueError."""
    for weight in weights.values():
        if (
            isinstance(weight, bool)
            or not isinstance(weight, (int, float))
            or weight < 0
            or not isfinite(weight)
        ):
            raise ValueError("Weights must be nonnegative finite number.")

def require_limit(k):
    """Require a nonnegative integer limit, excluding Booleans; otherwise raise ValueError."""
    if isinstance(k, bool) or not isinstance(k, int) or k < 0:
        raise ValueError("Limit must be a nonnegative integer.")


def validate_route_request(graph, start, goal, blocked):
    """Reject unknown endpoints, blocked names or adjacency references with ValueError."""
    if start not in graph or goal not in graph: 
        raise ValueError("Start and goal must exist in the graph.")

    for node in blocked:
        if node not in graph:
            raise ValueError("Blocked nodes must exist in the graph.")

    for neighbors in graph.values():
        for neighbor in neighbors:
            if neighbor not in graph:
                raise ValueError("Graph contains an unknown adjacency reference.")
