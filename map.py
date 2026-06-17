# map.py
"""Map data used by the pathfinding visualizer."""

import math


# Weighted graph: each city is a node and each road distance is an edge cost.
graph = {
    'Perth': {'Adelaide': 2700},
    'Adelaide': {'Perth': 2700, 'Melbourne': 730, 'Darwin': 2000},
    'Melbourne': {'Adelaide': 730, 'Canberra': 660, 'Hobart': 1100},
    'Canberra': {'Melbourne': 660, 'Sydney': 300, 'Newcastle': 180},
    'Sydney': {'Canberra': 300, 'Newcastle': 160, 'Brisbane': 920},
    'Brisbane': {'Sydney': 920, 'Gold Coast': 80},
    'Newcastle': {'Sydney': 160, 'Canberra': 180},
    'Darwin': {'Adelaide': 2000},
    'Hobart': {'Melbourne': 1100},
    'Gold Coast': {'Brisbane': 80}
}


# Canvas coordinates used for drawing nodes and estimating straight-line distance.
positions = {
    'Perth': (50, 450),
    'Darwin': (300, 50),
    'Adelaide': (400, 450),
    'Melbourne': (500, 550),
    'Hobart': (550, 650),
    'Canberra': (600, 500),
    'Sydney': (700, 480),
    'Newcastle': (720, 420),
    'Brisbane': (750, 250),
    'Gold Coast': (780, 300)
}


def get_heuristic_for_goal(goal_node):
    """Create a heuristic table using straight-line distance to the selected goal."""
    if goal_node not in positions:
        raise ValueError(f"Unknown goal node: {goal_node}")

    goal_x, goal_y = positions[goal_node]

    heuristic = {}
    for node, (x, y) in positions.items():
        distance = math.hypot(x - goal_x, y - goal_y)
        heuristic[node] = int(distance)

    return heuristic


# Default heuristic for the initial goal selection.
heuristic = get_heuristic_for_goal('Gold Coast')
