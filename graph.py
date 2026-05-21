import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.artist import Artist

# ----------------------------
# PARAMETERS
# ----------------------------
n = 8                  # number of vertices
p = 0.4                # probability for random graph
iterations = 20        # number of frames

# ----------------------------
# FIXED NODE POSITIONS
# ----------------------------
base_graph = nx.erdos_renyi_graph(n, p)
pos = nx.spring_layout(base_graph, seed=42)

# ----------------------------
# STORE FRAMES
# ----------------------------
fig, ax = plt.subplots(figsize=(6, 6))

previous_colors = None

def get_vertex_colors(matrix_power):
    """
    Create colors based on row sums of matrix power
    """
    weights = matrix_power.sum(axis=1)

    # normalize weights
    max_w = np.max(weights)

    if max_w == 0:
        return weights

    return weights / max_w


def update(frame) -> list[Artist]:
    global previous_colors

    ax.clear()

    # Create random graph
    G = nx.erdos_renyi_graph(n, p)

    # Adjacency matrix
    A = nx.to_numpy_array(G)

    # Compute A^k
    k = frame + 1
    A_power = np.linalg.matrix_power(A, k)

    # Get colors
    colors = get_vertex_colors(A_power)

    # Draw graph
    nx.draw(
        G,
        pos,
        ax=ax,
        with_labels=True,
        node_color=colors,
        cmap='viridis',
        node_size=700,
        font_color="white"
    )

    ax.set_title(f"Random Graph - A^{k}(G)")

    # Check stabilization
    if previous_colors is not None:
        if np.allclose(colors, previous_colors):
            print(f"Colors stabilized at iteration {k}")

    previous_colors = colors

    return [*ax.collections, *ax.texts, *ax.lines, *ax.patches]


# ----------------------------
# ANIMATION
# ----------------------------
ani = FuncAnimation(
    fig,
    update,
    frames=iterations,
    interval=1500,
    repeat=False
)

plt.show()

# Optional: Save animation
# ani.save("graph_animation.gif", writer="pillow")