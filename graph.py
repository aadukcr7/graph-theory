import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.artist import Artist

# ----------------------------
# PARAMETERS
# ----------------------------
n = 8             # number of vertices
p = 0.4                # probability for random graph
iterations = 10        # number of frames

# ----------------------------
# FIXED NODE POSITIONS
# ----------------------------
# Use a single fixed graph for the whole animation so colors are comparable
base_graph = nx.erdos_renyi_graph(n, p)
pos = nx.spring_layout(base_graph, seed=42)

# Precompute adjacency and row-normalized matrix (D^{-1} A)
A = nx.to_numpy_array(base_graph, dtype=float) # type: ignore
deg = A.sum(axis=1)
# Build D^{-1} safely (avoid division by zero for isolated nodes)
D_inv = np.zeros_like(A)
for i, d in enumerate(deg):
    if d > 0:
        D_inv[i, i] = 1.0 / d

A_norm = D_inv @ A

# Initial state vector for propagation
np.random.seed(67)
x0 = np.random.rand(n)

# Precompute propagated vectors for each iteration so vmin/vmax are consistent
x_seq = [x0.copy()]
for _ in range(1, iterations):
    x_seq.append(A_norm @ x_seq[-1])

# global vmin/vmax for consistent colormap across frames
vmin = min(np.min(x) for x in x_seq)
vmax = max(np.max(x) for x in x_seq)

# ----------------------------
# STORE FRAMES
# ----------------------------
fig, ax = plt.subplots(figsize=(6, 6))

def update(frame) -> list[Artist]:
    ax.clear()

    # Use the fixed base graph
    G = base_graph

    # Current propagated vector
    current_x = x_seq[frame]

    # Draw nodes with consistent colormap range
    nx.draw(
        G,
        pos,
        ax=ax,
        with_labels=True,
        node_color=current_x,
        cmap='viridis',
        vmin=vmin, # type: ignore
        vmax=vmax, # type: ignore
        node_size=700,
        font_color="white"
    )

    # Draw edge labels showing adjacency weights (1 for existing edges)
    edge_labels = {(u, v): int(A[u, v]) for u, v in G.edges()}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax, font_color='black')

    ax.set_title(f"Propagation iteration {frame}")

    # If all node values are (approximately) equal, stop the animation early
    if np.allclose(current_x, np.full_like(current_x, current_x[0])):
        print(f"All vertices same color at iteration {frame}. Stopping animation.")
        try:
            ani.event_source.stop()
        except Exception as e:
            print("Warning: could not stop animation:", e)

    return [*ax.collections, *ax.texts, *ax.lines, *ax.patches]


# ----------------------------
# ANIMATION
# ----------------------------
ani = FuncAnimation(fig, update, frames=iterations, interval=1000, repeat=False)

plt.show()

# Optional: Save animation
# ani.save("graph_animation.gif", writer="pillow")