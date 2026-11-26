# Intelligent Library Navigation Agent

An Artificial Intelligence course project that models a library as a graph and uses uninformed search algorithms to find a route from a starting section to a target section.

## Project Overview

The project represents seven library locations as states in an adjacency-list graph. The agent can move only between directly connected locations. Every movement has a cost of 1.

- **Default initial state:** Entrance
- **Default goal state:** CS (Computer Science)
- **State space:** Entrance, Reception, CS, Math, Physics, Literature, History
- **Implementation:** Python 3

## Library Graph

The connections are bidirectional:

- Entrance ↔ Reception
- Entrance ↔ History
- Entrance ↔ Math
- Reception ↔ CS
- Reception ↔ Literature
- Reception ↔ Physics
- Literature ↔ History
- Physics ↔ Math

## Search Algorithms

The program implements four search algorithms:

1. **Breadth-First Search (BFS):** Uses a FIFO queue and explores nodes level by level.
2. **Depth-First Search (DFS):** Uses a LIFO stack and explores one branch deeply before backtracking.
3. **Depth-Limited Search (DLS):** Performs depth-first search up to a specified depth limit (3 in the default run).
4. **Iterative Deepening Search (IDS):** Repeats depth-limited search with increasing depth limits.

For each algorithm, the program displays the expanded nodes, solution path when found, path cost, and number of movements.

## How to Run

1. Make sure Python 3 is installed.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python3 library_navigation_agent.py
```

## Changing the Start and Goal

Edit the following constants near the top of the Python file:

```python
INITIAL_STATE = "Entrance"
GOAL_STATE = "CS"
```

Use one of the exact state names in the graph.

## Notes and Assumptions

- The library is simplified into a discrete graph of seven locations.
- All valid transitions have equal cost (1).
- BFS finds a minimum-movement path under this equal-cost assumption.
- DFS does not generally guarantee an optimal path.
- The physical robot's sensing, obstacle avoidance, and motor control are outside the scope of this graph-search implementation.

## Project Structure

```text
aiproject/
├── library_navigation_agent.py
└── README.md
```
