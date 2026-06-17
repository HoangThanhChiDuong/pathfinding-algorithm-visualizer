# 🚀 Intelligent Agent - Pathfinding Visualizer

> **A Python desktop application demonstrating various graph search algorithms on an interactive map of Australia, built with strict adherence to Object-Oriented Software Engineering (OOSE) principles.**

![Python](https://img.shields.io/badge/Python-3.x-blue) ![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-darkgreen) ![Architecture](https://img.shields.io/badge/Architecture-MVC-orange) ![Design Patterns](https://img.shields.io/badge/Patterns-Observer_--_Strategy_--_Factory-purple)

## 📖 Project Background & Inspiration

This project originates from a classic academic problem in Artificial Intelligence: **State-Space Search & Pathfinding**.

Initially designed as a simple Command Line Interface (CLI) application, the original program executed algorithms from start to finish in a single monolithic block, making it difficult to analyze the step-by-step decision-making process of different heuristics.

To bridge the gap between academic theory and software engineering practices, I redesigned the entire system into a **Modern Desktop Visualization Application** using robust design patterns taught in Software Architecture.

## 💡 The Evolution: From Console to Desktop App

| Feature | Original Python Implementation | Upgraded Visualizer Project |
| :--- | :--- | :--- |
| **Interface** | Console / Command Line (CLI) | Interactive GUI (CustomTkinter & Canvas) |
| **Architecture** | Procedural / Monolithic | MVC (Model-View-Controller) |
| **Execution** | Run-to-finish | Steppable Timeline (Play/Pause, Step Forward/Backward) |
| **Heuristics** | Hardcoded Static Values | Dynamic Euclidean Distance (Auto-recalculated per goal) |
| **Patterns** | None | Observer, Strategy, Factory, State Management |

## ✨ Key Features

1.  **Interactive Map Visualization:**
    *   Renders an interactive map of Australia based on actual relative coordinates.
    *   Visual status color-coding: **Blue** (Unvisited), **Orange** (Frontier/Open Set), **Red** (Visited), **Yellow** (Current Node), and **Green** (Final Shortest Path).
2.  **Multiple Search Strategies (Strategy Pattern):**
    *   **A\* Search:** Explores the path using both path cost and heuristic estimates.
    *   **Uniform Cost Search (UCS):** Evaluates path cost solely ($g(n)$).
    *   **Greedy Best-First Search (GBFS):** Uses only the heuristic value ($h(n)$) to prioritize nodes.
    *   **Hill Climbing:** Demonstrates greedy local search, including realistic visualization of getting stuck in local optima.
3.  **Steppable Search Timeline:**
    *   Control execution like a media player: Play automatically, pause, step forward (`>>`), or rewind step-by-step (`<<`) using preserved execution snapshots.
4.  **Dynamic Heuristic Calculation:**
    *   Changing the Goal Node automatically triggers a recalculation of straight-line (Euclidean) distances from all other cities on the fly.
5.  **Clean OOSE Architecture:**
    *   **MVC Pattern:** Separation of computational logic, view rendering, and user input controller.
    *   **Observer Pattern:** The View registers as an observer of the Model and automatically redraws itself whenever the algorithm step changes.
    *   **Factory Pattern:** Instantiates search strategies dynamically based on GUI drop-down menus without messy conditional checks.

## 🛠️ Tech Stack

*   **Language:** Python 3.x
*   **GUI Framework:** CustomTkinter (Modern widget styling)
*   **Graphics rendering:** Tkinter Canvas
*   **Design Architecture:** Object-Oriented MVC

## 📸 Screenshots

<img width="1372" height="907" alt="image" src="https://github.com/user-attachments/assets/19e6ae7e-ab46-452f-a9ea-e6d789e0e436" />
<img width="1372" height="897" alt="image" src="https://github.com/user-attachments/assets/e62e5fcc-e423-43b0-b248-ccb22b13c170" />
<img width="1363" height="851" alt="image" src="https://github.com/user-attachments/assets/6e44cfec-b966-4d65-b8ec-a80f2d0fdf05" />

## ⚙️ Installation & Setup

Follow these simple steps to run the pathfinding visualizer locally.

### 1. Prerequisites
*   Python 3.8 or higher installed on your machine.

### 2. Install Dependencies
This project uses **CustomTkinter** for its modern dark-themed interface. Install it via pip:

```bash
pip install customtkinter
```

### 3. Run the Application
Navigate to the project root folder and execute the main script:
```bash
python main.py
```

## 🕹️ How to Use
1.  **Configure:** Select your **Start Node**, **Goal Node**, and **Algorithm** from the dropdowns in the sidebar.
2.  **Run:** Click the green **START / RESET** button. This will initialize the pathfinding and immediately begin the automatic step-by-step animation (advancing every 300ms).
3.  **Control:** 
    *   While the animation is playing, or after it has finished, you can manually navigate the execution timeline.
    *   Click **`<<`** to go back one step (rewind).
    *   Click **`>>`** to go forward one step (step forward).
