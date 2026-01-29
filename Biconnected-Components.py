from collections import defaultdict
import networkx as nx
import matplotlib.pyplot as plt
import itertools

# ---------------- Graph Class ----------------
class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = defaultdict(list)
        self.time = 0

    def add_edge(self, u, v):
        self.graph[u].append(v)
        self.graph[v].append(u)

    # DFS for AP & BCC
    def dfs(self, u, visited, disc, low, parent, st, ap, bcc):
        children = 0
        visited[u] = True
        disc[u] = low[u] = self.time
        self.time += 1

        for v in self.graph[u]:
            if not visited[v]:
                parent[v] = u
                children += 1
                st.append((u, v))

                self.dfs(v, visited, disc, low, parent, st, ap, bcc)

                low[u] = min(low[u], low[v])

                if (parent[u] == -1 and children > 1) or \
                   (parent[u] != -1 and low[v] >= disc[u]):
                    ap[u] = True
                    component = []
                    while st[-1] != (u, v):
                        component.append(st.pop())
                    component.append(st.pop())
                    bcc.append(component)

            elif v != parent[u] and disc[v] < disc[u]:
                low[u] = min(low[u], disc[v])
                st.append((u, v))

    def find_ap_and_bcc(self):
        visited = [False] * self.V
        disc = [0] * self.V
        low = [0] * self.V
        parent = [-1] * self.V
        ap = [False] * self.V
        st = []
        bcc = []

        for i in range(self.V):
            if not visited[i]:
                self.dfs(i, visited, disc, low, parent, st, ap, bcc)
                if st:
                    component = []
                    while st:
                        component.append(st.pop())
                    bcc.append(component)

        return ap, bcc


# ---------------- Visualization ----------------
def visualize_graph(V, edges, articulation_points, bccs):
    G = nx.Graph()
    G.add_nodes_from(range(V))
    G.add_edges_from(edges)

    pos = nx.spring_layout(G, seed=7)

    plt.figure(figsize=(14, 10))

    # Draw nodes
    node_colors = []
    for node in G.nodes():
        if node in articulation_points:
            node_colors.append("red")
        else:
            node_colors.append("lightblue")

    nx.draw_networkx_nodes(
        G, pos,
        node_color=node_colors,
        node_size=2500,
        edgecolors="black"
    )

    nx.draw_networkx_labels(
        G, pos,
        font_size=12,
        font_weight="bold"
    )

    # Draw Biconnected Components with different colors
    colors = itertools.cycle([
        "blue", "green", "purple", "orange",
        "brown", "pink", "cyan"
    ])

    for comp in bccs:
        color = next(colors)
        nx.draw_networkx_edges(
            G, pos,
            edgelist=comp,
            width=4,
            edge_color=color
        )

    plt.title(
        "Articulation Points and Biconnected Components\n"
        "Red Nodes = Articulation Points | Same Color Edges = One BCC",
        fontsize=15
    )

    plt.axis("off")
    plt.show()


# ---------------- Main ----------------
def main():
    V = int(input("Enter number of vertices: "))
    E = int(input("Enter number of edges: "))

    g = Graph(V)
    edges = []

    print("\nEnter edges (u v):")
    for _ in range(E):
        u, v = map(int, input().split())
        g.add_edge(u, v)
        edges.append((u, v))

    ap, bcc = g.find_ap_and_bcc()

    articulation_points = [i for i in range(V) if ap[i]]

    print("\nArticulation Points:")
    if articulation_points:
        print(articulation_points)
    else:
        print("None")

    print("\nBiconnected Components:")
    for i, comp in enumerate(bcc, 1):
        print(f"Component {i}: {comp}")

    visualize_graph(V, edges, articulation_points, bcc)


if __name__ == "__main__":
    main()
