# main.py
"""Application entry point for the pathfinding visualizer."""

from controller import PathfindingController
from map import graph, heuristic, positions
from model import PathfindingModel
from view import MapView


def main():
    controller = PathfindingController()
    model = PathfindingModel(graph, positions, heuristic)
    app = MapView(model, controller)

    controller.set_mvc(model, app)

    print("Application is running...")
    app.mainloop()


if __name__ == "__main__":
    main()
