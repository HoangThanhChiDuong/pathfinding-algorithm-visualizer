# algorithm.py
"""Search strategies used by the pathfinding visualizer."""

import copy
import heapq
from abc import ABC, abstractmethod


class SearchStrategy(ABC):
    """Base interface for all search algorithms."""

    @abstractmethod
    def search(self, graph, start, goal, heuristic):
        pass

    def reconstruct_path(self, came_from, current):
        """Rebuild the final path by following parent links from goal to start."""
        path = []
        while current is not None:
            path.append(current)
            current = came_from.get(current)
        return path[::-1]


class AStarStrategy(SearchStrategy):
    def search(self, graph, start, goal, heu):
        open_set = [(heu[start], start)]
        came_from = {start: None}
        g_score = {node: float('inf') for node in graph}
        g_score[start] = 0
        visited = set()

        while open_set:
            # Yield a snapshot before expanding the next node so the UI can animate it.
            yield {
                "type": "running",
                "current": open_set[0][1],
                "open_set": [item[1] for item in open_set],
                "visited": list(visited),
                "came_from": copy.deepcopy(came_from)
            }

            _, current = heapq.heappop(open_set)
            if current == goal:
                yield {
                    "type": "finished",
                    "path": self.reconstruct_path(came_from, goal),
                    "cost": g_score[goal],
                    "visited": list(visited),
                    "current": goal,
                    "open_set": [item[1] for item in open_set]
                }
                return

            visited.add(current)

            for neighbor, cost in graph[current].items():
                tentative_g_score = g_score[current] + cost
                if tentative_g_score < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    f_score = tentative_g_score + heu.get(neighbor, 0)
                    heapq.heappush(open_set, (f_score, neighbor))


class UCSStrategy(SearchStrategy):
    def search(self, graph, start, goal, heu):
        frontier = [(0, start)]
        came_from = {start: None}
        cost_so_far = {start: 0}
        visited = set()

        while frontier:
            yield {
                "type": "running",
                "current": frontier[0][1],
                "open_set": [item[1] for item in frontier],
                "visited": list(visited),
                "came_from": copy.deepcopy(came_from)
            }

            current_cost, current = heapq.heappop(frontier)
            if current == goal:
                yield {
                    "type": "finished",
                    "path": self.reconstruct_path(came_from, goal),
                    "cost": cost_so_far[goal],
                    "visited": list(visited),
                    "current": goal,
                    "open_set": [item[1] for item in frontier]
                }
                return

            visited.add(current)

            for neighbor, cost in graph.get(current, {}).items():
                new_cost = cost_so_far[current] + cost
                if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                    cost_so_far[neighbor] = new_cost
                    heapq.heappush(frontier, (new_cost, neighbor))
                    came_from[neighbor] = current


class GBFSStrategy(SearchStrategy):
    def search(self, graph, start, goal, heu):
        open_set = [(heu[start], start)]
        frontier_set = {start}
        came_from = {start: None}
        visited = set()

        while open_set:
            yield {
                "type": "running",
                "current": open_set[0][1],
                "open_set": [item[1] for item in open_set],
                "visited": list(visited),
                "came_from": copy.deepcopy(came_from)
            }

            _, current = heapq.heappop(open_set)
            frontier_set.discard(current)

            if current in visited:
                continue

            if current == goal:
                yield {
                    "type": "finished",
                    "path": self.reconstruct_path(came_from, goal),
                    "visited": list(visited),
                    "current": goal,
                    "open_set": [item[1] for item in open_set]
                }
                return

            visited.add(current)
            for neighbor in graph[current]:
                # Prevent duplicate frontier entries while still allowing unvisited nodes to wait for expansion.
                if neighbor not in visited and neighbor not in frontier_set:
                    came_from[neighbor] = current
                    heapq.heappush(open_set, (heu[neighbor], neighbor))
                    frontier_set.add(neighbor)


class HillClimbingStrategy(SearchStrategy):
    def search(self, graph, start, goal, heu):
        current = start
        path = [current]
        visited = []

        while current != goal:
            visited.append(current)
            yield {
                "type": "running",
                "current": current,
                "open_set": list(graph.get(current, {}).keys()),
                "visited": list(visited),
                "came_from": {}
            }

            best_neighbor = current
            for neighbor in graph.get(current, []):
                if heu[neighbor] < heu[best_neighbor]:
                    best_neighbor = neighbor

            if best_neighbor == current:
                # No neighbor improves the heuristic, so Hill Climbing stops at a local optimum.
                yield {
                    "type": "finished",
                    "path": path,
                    "stuck": True,
                    "visited": list(visited),
                    "current": current,
                    "open_set": []
                }
                return

            current = best_neighbor
            path.append(current)

        yield {
            "type": "finished",
            "path": path,
            "visited": list(visited),
            "current": current,
            "open_set": []
        }


class AlgorithmFactory:
    """Create a search strategy from the selected algorithm name."""

    @staticmethod
    def get_strategy(name):
        strategies = {
            "A*": AStarStrategy,
            "UCS": UCSStrategy,
            "Greedy BFS": GBFSStrategy,
            "Hill Climbing": HillClimbingStrategy
        }
        strategy_class = strategies.get(name)
        return strategy_class() if strategy_class else None
