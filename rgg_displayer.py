from rgg_reader import RggReader
import matplotlib.pyplot as plt


reader = RggReader("graphs/graph_coords500.txt")
nodes, edges = reader.read_rgg_graph()

# 1. Define exact (x, y) coordinates for each node
nodes = {
    "A": (1, 2),
    "B": (4, 5),
    "C": (5, 1),
    "D": (2, 4),
}

# 2. Define connections (edges) between nodes
edges = [("A", "B"), ("A", "C"), ("B", "C"), ("D", "B")]

fig, ax = plt.subplots(figsize=(6, 5))

# Draw edges first (zorder=1)
for start, end in edges:
  x_vals = [nodes[start][0], nodes[end][0]]
  y_vals = [nodes[start][1], nodes[end][1]]
  ax.plot(x_vals, y_vals, color="gray", linewidth=2, zorder=1)

# Draw nodes and labels on top (zorder=2 and 3)
for label, (x, y) in nodes.items():
  ax.scatter(x, y, s=500, color="#4A90E2", edgecolors="black", zorder=2)

ax.set_xlim(0, 6)
ax.set_ylim(0, 6)
ax.grid(True, linestyle="--", alpha=0.5)
plt.show()