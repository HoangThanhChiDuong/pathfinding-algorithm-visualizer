# model.py
"""Model layer for storing algorithm state and notifying the view."""

import math


class Subject:
    """Simple observable base class for the Observer pattern."""

    def __init__(self):
        self._observers = []

    def attach(self, observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def notify(self):
        for observer in self._observers:
            observer.update(self)


class PathfindingModel(Subject):
    def __init__(self, graph, positions, heuristic):
        super().__init__()
        self.graph = graph
        self.positions = positions
        self.heuristic = heuristic

        # History allows the user to step forward and backward through the visualization.
        self.history = []
        self.current_step_index = -1
        self.algorithm_generator = None
        self.is_finished = False

        self.final_path = []
        self.total_cost = 0

    def get_heuristic_for_goal(self, goal_node):
        """Calculate a goal-specific heuristic from the canvas coordinates."""
        if goal_node not in self.positions:
            raise ValueError(f"Unknown goal node: {goal_node}")

        goal_x, goal_y = self.positions[goal_node]

        return {
            node: int(math.hypot(x - goal_x, y - goal_y))
            for node, (x, y) in self.positions.items()
        }

    def update_heuristic_for_goal(self, goal_node):
        """Update the model heuristic when the user selects a new goal node."""
        self.heuristic = self.get_heuristic_for_goal(goal_node)
        return self.heuristic

    def reset(self):
        """Clear the current run before starting a new visualization."""
        self.history = []
        self.current_step_index = -1
        self.algorithm_generator = None
        self.is_finished = False
        self.final_path = []
        self.total_cost = 0
        self.notify()

    def set_algorithm(self, strategy_generator):
        """Store the selected algorithm generator and load its first state."""
        self.reset()
        self.algorithm_generator = strategy_generator
        self.step_forward()

    def step_forward(self):
        """Move one step forward in the algorithm history."""
        if self.current_step_index < len(self.history) - 1:
            self.current_step_index += 1
            self.notify()
            return True

        if not self.is_finished and self.algorithm_generator:
            try:
                state = next(self.algorithm_generator)
                self.history.append(state)
                self.current_step_index += 1

                if state['type'] == 'finished':
                    self.is_finished = True
                    self.final_path = state['path']
                    self.total_cost = state.get('cost', 0)

                self.notify()
                return True
            except StopIteration:
                self.is_finished = True
        return False

    def step_backward(self):
        """Move one step backward in the algorithm history."""
        if self.current_step_index > 0:
            self.current_step_index -= 1
            self.notify()
            return True
        return False

    def get_current_state(self):
        """Return the current algorithm snapshot for the view."""
        if 0 <= self.current_step_index < len(self.history):
            return self.history[self.current_step_index]
        return None
