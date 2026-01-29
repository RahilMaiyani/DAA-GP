import networkx as nx
import matplotlib.pyplot as plt

INF = float('inf')

# ---------------- Dijkstra with Step-by-Step Table ----------------
def dijkstra(adj, n, src):
    dist = [INF] * n
    parent = [-1] * n
    visited = [False] * n

    dist[src] = 0

    print("\n--- Dijkstra Algorithm (Step-by-Step) ---")
    print("Step | Selected Vertex | Distance Array")
    print("----------------------------------------")

    step = 1
    for _ in range(n):
        u = -1
        min_dist = INF
        for i in range(n):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                u = i

        if u == -1:
            break

        visited[u] = True
        print(f"{step:^4} | {u:^15} | {dist}")
        step += 1

        for v, w in adj[u]:
            if not visited[v] and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u

    return dist, parent


# ---------------- Path Reconstruction ----------------
def get_path(parent, src, dest):
    path = []
    while dest != -1:
        path.append(dest)
        dest = parent[dest]
    path.reverse()
    return path


# ---------------- Graph Visualization (WITH ARROWS) ----------------
def visualize_graph(n, edges, path):
    G = nx.DiGraph()
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)

    pos = nx.spring_layout(G, seed=10)

    plt.figure(figsize=(14, 10))

    # Nodes
    nx.draw_networkx_nodes(
        G, pos,
        node_size=2000,
        node_color="lightblue",
        edgecolors="black"
    )

    # Normal directed edges (FORCE arrows)
    nx.draw_networkx_edges(
        G, pos,
        edgelist=G.edges(),
        width=2,
        edge_color="gray",
        arrows=True,
        arrowstyle="-|>",
        arrowsize=30,
        min_source_margin=15,
        min_target_margin=15
    )

    # Node labels
    nx.draw_networkx_labels(
        G, pos,
        font_size=12,
        font_weight="bold"
    )

    # Shortest path edges (curved, transparent, arrows)
    if path and len(path) > 1:
        path_edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(
            G, pos,
            edgelist=path_edges,
            width=4,
            edge_color="red",
            arrows=True,
            arrowstyle="-|>",
            arrowsize=30,
            alpha=0.7,
            connectionstyle="arc3,rad=0.2",
            min_source_margin=15,
            min_target_margin=15
        )

    # Edge weight labels (draw LAST so they stay visible)
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(
        G, pos,
        edge_labels=edge_labels,
        font_size=11,
        label_pos=0.35,
        rotate=False,
        bbox=dict(
            boxstyle="round,pad=0.25",
            fc="white",
            ec="none"
        )
    )

    plt.title(
        "Directed Graph – Shortest Path using Dijkstra’s Algorithm\n"
        "(Red arrows = minimum cost path)",
        fontsize=15
    )
    plt.axis("off")
    plt.show()


# ---------------- Main Program ----------------
def main():
    n = int(input("Enter number of vertices: "))
    e = int(input("Enter number of edges: "))

    adj = [[] for _ in range(n)]
    edges = []

    print("\nEnter edges (u v weight):")
    for _ in range(e):
        u, v, w = map(int, input().split())
        adj[u].append((v, w))
        edges.append((u, v, w))

    src = int(input("\nEnter source vertex: "))
    dest = int(input("Enter destination vertex: "))

    dist, parent = dijkstra(adj, n, src)
    path = get_path(parent, src, dest)

    print("\n--- Final Result ---")
    print("Shortest Distance:", dist[dest])
    print("Shortest Path:", path)

    visualize_graph(n, edges, path)


if __name__ == "__main__":
    main()
