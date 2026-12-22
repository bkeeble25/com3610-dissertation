from rgg_reader import RggReader
import matplotlib.pyplot as plt


reader = RggReader("graphs/graph_coords100.txt")
nodes, edges = reader.read_rgg_graph()

fig, ax = plt.subplots(figsize=(1, 1))
ax.set_aspect("equal", adjustable="box")

# Draw edges first (zorder=1)
i = 0
for edge in edges:
    if i % 500 == 0:
        print(f"{i} edges drawn")

    start = edge.startNode
    end = edge.endNode
    x_vals = [start.x, end.x]
    y_vals = [start.y, end.y]
    ax.plot(x_vals, y_vals, color="gray", linewidth=0.5, zorder=1)

    i +=1

# Draw nodes and labels on top (zorder=2 and 3)
for node in nodes:
    ax.scatter(node.x, node.y, s=10, color="#000000", edgecolors="black", zorder=2)

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.grid(False, linestyle="--", alpha=0.5)
plt.show()