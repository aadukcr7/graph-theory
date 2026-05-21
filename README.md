# Graph propagation & visualization

This repository contains a small Python script that demonstrates propagation on a graph using a row-normalized adjacency matrix and visualizes the per-node values as a consistent colormap animation.

Main script: [graph.py](graph.py#L1)

## What this project does
- Builds a single Erdős–Rényi random graph (fixed for the whole run) and computes its adjacency matrix A.
- Constructs the row-normalized matrix D^{-1} A (so each row sums to 1 for non-isolated nodes) and uses it to propagate a state vector x via x_{t+1} = D^{-1} A x_t.
- Precomputes the propagated vectors for a user-defined number of iterations and animates the node values with Matplotlib, using a single global color range so colors are comparable between frames.
- Edge weight labels are hidden by default; the code includes commented lines to re-enable them if desired.

## Why this is useful
- Demonstrates how local averaging / propagation spreads values through a network and how node scores evolve under repeated application of a (row-normalized) adjacency operator.
- Provides a stable visual comparison across iterations by using a fixed graph, a fixed layout, and a global colormap range (vmin/vmax).

## Implementation notes (how it works)
- Graph: Erdős–Rényi random graph generated once at the top of the script. Node positions are computed using `nx.spring_layout` and kept fixed so nodes do not jump between frames.
- Matrix math: The adjacency matrix A is converted to a NumPy array. The diagonal matrix D^{-1} is constructed safely (isolated nodes get zero row in D^{-1}), and A_norm = D^{-1} A is computed.
- Propagation: An initial random state vector x0 is generated (seeded for reproducibility) and iteratively multiplied by A_norm to produce x_seq for all frames.
- Visualization: Nodes are colored by their scalar value in each frame. A single `vmin`/`vmax` is used across frames so color corresponds to absolute value rather than per-frame relative value.

## Requirements
- Python 3.8 or later
- Dependencies:

```bash
pip install networkx matplotlib numpy
# optional (to save GIFs): pip install pillow
```

## Usage
Run the animation (from the repository root):

```bash
python "c:\Users\kcaad\OneDrive\Desktop\graph theory\graph.py"
```

To save the resulting animation as a GIF, uncomment the `ani.save(...)` line near the bottom of `graph.py` and ensure `pillow` is installed.

## Quick configuration
- `n` — number of nodes
- `p` — Erdős–Rényi edge probability
- `iterations` — number of frames / propagation steps
- `interval` — millisecond delay between frames in `FuncAnimation`
- `seed` values — two seeds are used: one for graph layout and one for the initial random state vector; change them to make runs reproducible or different.

## Options & extensions
- Show edge weights: to display edge labels set the edge-label lines (near where `nx.draw_networkx_edge_labels` is commented) uncommented.
- Alternate visualizations: if you instead want to visualize row-sums of A^k (walk counts of length k), that can be added as an alternate mode — the current script implements diffusion-style propagation (D^{-1} A).
- Larger graphs: for larger `n` you may want to reduce node label size or disable labels for clarity.

## Notes & caveats
- Isolated nodes (degree 0) are given zero rows in D^{-1}; they therefore remain at zero during propagation.
- The script seeds random generators to produce reproducible layouts and initial vectors. Remove the seeds to get different random instances on each run.

## License
No license is specified. Use and adapt the code for educational purposes. If you want a permissive license, add an `MIT` or `Apache-2.0` license file.

---
If you'd like, I can:
1. Add an option that toggles between A^k (walk counts) and D^{-1}A propagation modes.
2. Automatically save an animated GIF after rendering.
3. Remove labels and optimize layout for larger graphs.

Tell me which of these (if any) you want next and I will implement it.
