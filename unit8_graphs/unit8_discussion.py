"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    if start not in graph:
        return []

    visited = {start}

    visit_ord = []

    item_queue = deque([start])

    while item_queue:

        current = item_queue.popleft()
        visit_ord.append(current)

        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                item_queue.append(neighbor)

    return visit_ord

def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    print("TODO: Create and display a graph.")

    campus = {
        "Library": ["Cafeteria", "Main Office"],
        "Dorms": ["Auditorium", "Gym", "Main Office"],
        "Cafeteria": ["Science Hall", "Library"],
        "Main Office": ["Dorms", "Library"],
        "Science Hall": ["Cafeteria"],
        "Gym": ["Dorms", "Auditorium"],
        "Auditorium": ["Dorms", "Gym"]
    }

    print("Campus Graph:")
    for building, neighbors in campus.items():
        paths = ", ".join(neighbors)
        print(f"{building} -> {paths}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    print("TODO: Perform and explain BFS traversal.")

    start_point = "Library"

    starting_order = bfs(campus, start_point)

    print(f"Original Path = {start_point}\n {" -> ".join(starting_order)}")

    campus["Library"].append("Gym")
    campus["Gym"].append("Library")
    campus["Computer Lab"] = ["Science Hall"]
    campus["Science Hall"].append("Computer Lab")

    new_order = bfs(campus, start_point)

    print(f"New Path = {start_point}\n {" -> ".join(new_order)}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Start from a different node.
    new_start_point = "Science Hall"

    print(f"Path = {new_start_point}\n {" -> ".join(bfs(campus, new_start_point))}")

    # Handle a missing start node safely
    missing_node = "Track"
    print(f"Missing Node Path = {missing_node}\n {" -> ".join(bfs(campus, missing_node))}")

if __name__ == "__main__":
    main()