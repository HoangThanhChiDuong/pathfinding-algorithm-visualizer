# view.py
"""CustomTkinter view for displaying the map and algorithm animation."""

import tkinter as tk
import customtkinter as ctk


class MapView(ctk.CTk):
    def __init__(self, model, controller):
        super().__init__()

        self.model = model
        self.controller = controller

        self.model.attach(self)

        self.title("Intelligent Agent - Pathfinding Visualization")
        self.geometry("1100x700")
        ctk.set_appearance_mode("dark")

        # Two-column layout: controls on the left, map canvas on the right.
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.setup_sidebar()
        self.setup_canvas()
        self.draw_base_map()

    def setup_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        self.logo_label = ctk.CTkLabel(self.sidebar, text="AI SEARCH", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.pack(pady=20)

        node_names = list(self.model.positions.keys())

        self.start_label = ctk.CTkLabel(self.sidebar, text="Start Node:")
        self.start_label.pack()
        self.start_dropdown = ctk.CTkOptionMenu(self.sidebar, values=node_names)
        self.start_dropdown.pack(pady=5)

        self.end_label = ctk.CTkLabel(self.sidebar, text="Goal Node:")
        self.end_label.pack()
        self.end_dropdown = ctk.CTkOptionMenu(self.sidebar, values=node_names)
        self.end_dropdown.set("Gold Coast")
        self.end_dropdown.pack(pady=5)

        self.algo_label = ctk.CTkLabel(self.sidebar, text="Algorithm:")
        self.algo_label.pack()
        self.algo_dropdown = ctk.CTkOptionMenu(self.sidebar, values=["A*", "UCS", "Greedy BFS", "Hill Climbing"])
        self.algo_dropdown.pack(pady=5)

        self.btn_run = ctk.CTkButton(self.sidebar, text="START / RESET", fg_color="green", command=self.controller.handle_start)
        self.btn_run.pack(pady=20)

        self.control_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.control_frame.pack(pady=10)

        self.btn_prev = ctk.CTkButton(self.control_frame, text="<<", width=60, command=self.model.step_backward)
        self.btn_prev.grid(row=0, column=0, padx=5)

        self.btn_next = ctk.CTkButton(self.control_frame, text=">>", width=60, command=self.model.step_forward)
        self.btn_next.grid(row=0, column=1, padx=5)

        self.info_label = ctk.CTkLabel(self.sidebar, text="Step: 0\nCost: 0", justify="left")
        self.info_label.pack(pady=20)

        self.legend_label = ctk.CTkLabel(
            self.sidebar,
            text="Node Status Guide:\nBlue = Unvisited\nOrange = Open Set\nRed = Visited\nYellow = Current\nGreen = Final Path",
            justify="left"
        )
        self.legend_label.pack(pady=10)

    def setup_canvas(self):
        self.canvas = tk.Canvas(self, bg="#242424", highlightthickness=0)
        self.canvas.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

    def draw_base_map(self):
        self.canvas.delete("all")

        graph = self.model.graph
        positions = self.model.positions

        for node, neighbors in graph.items():
            x1, y1 = positions[node]
            for neighbor in neighbors:
                x2, y2 = positions[neighbor]
                self.canvas.create_line(x1, y1, x2, y2, fill="#444444", width=2)

        for node, (x, y) in positions.items():
            self.canvas.create_oval(x - 10, y - 10, x + 10, y + 10, fill="#1f538d", outline="white", tags=node)
            self.canvas.create_text(x, y + 25, text=node, fill="white", font=("Arial", 10, "bold"))

    def update(self, model):
        """Redraw the map whenever the model publishes a new algorithm state."""
        state = model.get_current_state()
        if not state:
            self.draw_base_map()
            return

        positions = model.positions
        self.draw_base_map()

        visited_nodes = state.get('visited', [])
        open_nodes = state.get('open_set', [])
        curr = state.get('current')

        # Draw frontier nodes before visited/current nodes so important states stay visible.
        for node in open_nodes:
            if node in positions and node not in visited_nodes and node != curr:
                x, y = positions[node]
                self.canvas.create_oval(x - 12, y - 12, x + 12, y + 12, fill="#f39c12", outline="white", width=2)

        for node in visited_nodes:
            if node in positions:
                x, y = positions[node]
                self.canvas.create_oval(x - 12, y - 12, x + 12, y + 12, fill="#e74c3c", outline="white")

        if curr in positions:
            x, y = positions[curr]
            self.canvas.create_oval(x - 12, y - 12, x + 12, y + 12, fill="#f1c40f", outline="black")

        if state['type'] == 'finished':
            path = state['path']

            for i in range(len(path) - 1):
                x1, y1 = positions[path[i]]
                x2, y2 = positions[path[i + 1]]
                self.canvas.create_line(x1, y1, x2, y2, fill="#1b5e20", width=8)
                self.canvas.create_line(x1, y1, x2, y2, fill="#2ecc71", width=4)

            for node in path:
                x, y = positions[node]
                self.canvas.create_oval(x - 12, y - 12, x + 12, y + 12, fill="#2ecc71", outline="white", width=2)

            cost_str = f"Cost: {state.get('cost', 'N/A')}"
            stuck_str = "\nSTUCK" if state.get('stuck') else ""
            self.info_label.configure(
                text=f"FINISHED{stuck_str}\n{cost_str}\nSteps: {model.current_step_index}",
                text_color="#2ecc71" if not state.get('stuck') else "#e74c3c"
            )
        else:
            self.info_label.configure(
                text=f"STEP {model.current_step_index}\nNode: {state.get('current')}\nOpen set: {len(open_nodes)}\nVisited: {len(visited_nodes)}",
                text_color="white"
            )
