# controller.py
"""Controller layer that connects UI actions to the pathfinding model."""

from algorithm import AlgorithmFactory


class PathfindingController:
    def __init__(self):
        self.model = None
        self.view = None
        self._auto_playing = False

    def set_mvc(self, model, view):
        self.model = model
        self.view = view

    def handle_start(self):
        """Start or reset the selected pathfinding visualization."""
        self._auto_playing = False

        start_node = self.view.start_dropdown.get()
        goal_node = self.view.end_dropdown.get()
        algo_name = self.view.algo_dropdown.get()

        strategy = AlgorithmFactory.get_strategy(algo_name)
        if strategy is None:
            raise ValueError(f"Unknown algorithm: {algo_name}")

        # Recalculate the heuristic for the currently selected goal node.
        current_heuristic = self.model.update_heuristic_for_goal(goal_node)

        generator = strategy.search(self.model.graph, start_node, goal_node, current_heuristic)
        self.model.set_algorithm(generator)

        self._auto_playing = True
        self.auto_step()

    def auto_step(self):
        """Advance the algorithm automatically to create an animation effect."""
        if self._auto_playing and not self.model.is_finished:
            success = self.model.step_forward()
            if success:
                self.view.after(300, self.auto_step)
            else:
                self._auto_playing = False
