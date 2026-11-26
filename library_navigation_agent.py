# ============================================================
# Intelligent Library Navigation Agent
# Artificial Intelligence Project
# Python 3
# Search Algorithms: BFS, DFS, DLS, IDS
# ============================================================

from collections import deque


# ------------------------------------------------------------
# 1. State Space Representation (Adjacency List)
# ------------------------------------------------------------

library_graph = {
    "Entrance": ["Reception", "History", "Math"],
    "Reception": ["Entrance", "CS", "Literature", "Physics"],
    "CS": ["Reception"],
    "Literature": ["Reception", "History"],
    "Physics": ["Reception", "Math"],
    "History": ["Entrance", "Literature"],
    "Math": ["Entrance", "Physics"]
}


# ------------------------------------------------------------
# 2. Initial State and Goal State
# ------------------------------------------------------------

INITIAL_STATE = "Entrance"
GOAL_STATE = "CS"

# Every movement between two connected sections costs 1.
STEP_COST = 1


# ------------------------------------------------------------
# 3. Calculate Path Cost
# ------------------------------------------------------------

def calculate_path_cost(path):
    """Calculate the total cost of a path."""
    if not path:
        return 0

    return (len(path) - 1) * STEP_COST


# ------------------------------------------------------------
# 4. Breadth-First Search (BFS)
# ------------------------------------------------------------

def bfs(graph, start, goal):
    """Explore the graph level by level using a FIFO queue."""
    queue = deque([[start]])
    visited = set()
    expanded = []

    while queue:
        path = queue.popleft()
        current_node = path[-1]

        if current_node in visited:
            continue

        visited.add(current_node)
        expanded.append(current_node)

        if current_node == goal:
            return expanded, path

        for neighbor in graph[current_node]:
            if neighbor not in visited:
                queue.append(path + [neighbor])

    return expanded, None


# ------------------------------------------------------------
# 5. Depth-First Search (DFS)
# ------------------------------------------------------------

def dfs(graph, start, goal):
    """Explore one branch deeply using a LIFO stack."""
    stack = [[start]]
    visited = set()
    expanded = []

    while stack:
        path = stack.pop()
        current_node = path[-1]

        if current_node in visited:
            continue

        visited.add(current_node)
        expanded.append(current_node)

        if current_node == goal:
            return expanded, path

        # Reverse neighbors to preserve adjacency-list order
        # when using a LIFO stack.
        for neighbor in reversed(graph[current_node]):
            if neighbor not in visited:
                stack.append(path + [neighbor])

    return expanded, None


# ------------------------------------------------------------
# 6. Depth-Limited Search (DLS)
# ------------------------------------------------------------

def dls(graph, start, goal, depth_limit):
    """Perform DFS without exploring beyond depth_limit."""
    expanded = []

    def recursive_dls(current_node, path, depth):
        expanded.append(current_node)

        if current_node == goal:
            return path

        if depth == depth_limit:
            return None

        for neighbor in graph[current_node]:
            # Avoid cycles in the current path.
            if neighbor not in path:
                result = recursive_dls(
                    neighbor,
                    path + [neighbor],
                    depth + 1
                )

                if result is not None:
                    return result

        return None

    solution = recursive_dls(start, [start], 0)
    return expanded, solution


# ------------------------------------------------------------
# 7. Iterative Deepening Search (IDS)
# ------------------------------------------------------------

def ids(graph, start, goal, max_depth):
    """Run DLS repeatedly with an increasing depth limit."""
    all_expanded = []

    for depth_limit in range(max_depth + 1):
        print(f"\\nSearching with depth limit = {depth_limit}")

        expanded, solution = dls(
            graph,
            start,
            goal,
            depth_limit
        )

        all_expanded.extend(expanded)
        print("Visited / Expanded:", " -> ".join(expanded))

        if solution is not None:
            return all_expanded, solution, depth_limit

    return all_expanded, None, None


# ------------------------------------------------------------
# 8. Display Search Results
# ------------------------------------------------------------

def display_results(algorithm_name, expanded, path):
    print("\\n" + "=" * 60)
    print(f"Algorithm: {algorithm_name}")
    print("=" * 60)

    print("\\nVisited / Expanded Nodes:")
    print(" -> ".join(expanded) if expanded else "None")

    if path is not None:
        print("\\nSolution Path:")
        print(" -> ".join(path))

        print("\\nPath Cost:")
        print(calculate_path_cost(path))

        print("\\nNumber of Movements:")
        print(len(path) - 1)
    else:
        print("\\nNo solution found.")

    print("=" * 60)


# ------------------------------------------------------------
# 9. Run All Search Algorithms
# ------------------------------------------------------------

def run_search_algorithms(start, goal):
    print("\\nINTELLIGENT LIBRARY NAVIGATION AGENT")
    print("-" * 60)
    print("Initial State:", start)
    print("Goal State:", goal)

    # Breadth-First Search
    expanded, path = bfs(library_graph, start, goal)
    display_results("Breadth-First Search (BFS)", expanded, path)

    # Depth-First Search
    expanded, path = dfs(library_graph, start, goal)
    display_results("Depth-First Search (DFS)", expanded, path)

    # Depth-Limited Search
    depth_limit = 3
    expanded, path = dls(library_graph, start, goal, depth_limit)
    display_results(
        f"Depth-Limited Search (DLS), Limit = {depth_limit}",
        expanded,
        path
    )

    # Iterative Deepening Search
    max_depth = len(library_graph) - 1
    expanded, path, found_depth = ids(
        library_graph,
        start,
        goal,
        max_depth
    )
    display_results("Iterative Deepening Search (IDS)", expanded, path)

    if found_depth is not None:
        print("Goal Found At Depth:", found_depth)


# ------------------------------------------------------------
# 10. Main Program
# ------------------------------------------------------------

if __name__ == "__main__":
    run_search_algorithms(INITIAL_STATE, GOAL_STATE)
