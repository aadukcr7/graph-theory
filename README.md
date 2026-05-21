**Project Overview**
- **Description:** Visualize how powers of a graph's adjacency matrix highlight the number of walks between vertices and how node "importance" (walk counts) evolves.
- **Main file:** [graph.py](graph.py#L1-L200)

**What is being done**
- **Generate graphs:** The script creates an Erdős–Rényi random graph each animation frame.
- **Compute matrix powers:** For each frame k the adjacency matrix A is raised to the power k (A^k). Row sums of A^k count the number of walks of length k starting at each vertex.
- **Color nodes by walk counts:** Row-sum weights are normalized and mapped to a colormap so node colors show relative walk counts.
- **Animate:** A Matplotlib `FuncAnimation` shows how node colors evolve as k increases.

**How it is being done**
- **Libraries used:** `networkx` (graph generation and adjacency), `numpy` (matrix operations), `matplotlib` (drawing + animation).
- **Fixed layout:** The initial spring layout is computed once so node positions remain stable between frames for easy visual comparison.
- **Normalization:** Row-sums are normalized by the maximum row-sum to produce values in [0,1] for the colormap.
- **Stabilization check:** The code compares node-color vectors between consecutive frames and prints when they stabilize.

**Why this is useful**
- Visual intuition: A^k encodes counts of walks of length k; visualizing row-sum evolution helps build intuition about connectivity, centrality, and how influence propagates through a network.
- Educational demos: Useful for teaching graph theory, random graphs, and matrix-based interpretations of paths/walks.

**Requirements**
- Python 3.8+
- Install dependencies:

```bash
pip install networkx matplotlib numpy
# optional (to save GIFs): pip install pillow
```

**Usage**
- Run the animation:

```bash
python graph.py
```

- To save the animation as a GIF, uncomment or call the `ani.save(...)` line near the end of `graph.py`.

**Quick configuration**
- Edit the top parameters in `graph.py` to change:
  - `n` (number of vertices)
  - `p` (edge probability for Erdős–Rényi graph)
  - `iterations` (number of animation frames / k values)
  - `interval` in `FuncAnimation` (delay between frames in milliseconds)

**Notes & suggestions**
- Currently the script generates a new random graph each frame but uses a fixed node layout derived from a single base graph. If you'd prefer to animate powers of a single fixed graph instead, replace the graph generation inside `update()` with the precomputed `base_graph`.

**License & attribution**
- No license specified. Use and adapt freely for educational purposes.
