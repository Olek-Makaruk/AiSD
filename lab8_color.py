import polska
from lab8_graph import Node, Matrix, Graph, GraphMatrix, GraphDict

def color_graph(graph, method = 'DFS'):

    all_ids = list(graph.vertices())
    if not all_ids:
        return []

    stack = [all_ids[0]]
    visited = set()
    node_colors = {}

    while stack:
        if method == 'DFS':
            s = stack.pop()
        elif method == 'BFS':
            s = stack.pop(0)
        
        if s in visited:
            continue

        visited.add(s)
        occupied_colors = set()

        for nbr_id, _ in graph.neighbours(s):
            if nbr_id not in visited:
                stack.append(nbr_id)

            if nbr_id in node_colors:
                occupied_colors.add(node_colors[nbr_id])

        lowest_color = 0
        while lowest_color in occupied_colors:
            lowest_color += 1

        node_colors[s] = lowest_color

    result = []
    for vtx_id, color in node_colors.items():
        node = graph.get_vertex(vtx_id) # Wyciągamy obiekt Node z grafu
        result.append((node.key, color)) # Z Node wyciągamy pole 'key' (literę)
        
    return result