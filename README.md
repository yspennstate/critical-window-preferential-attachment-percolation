# The critical window for percolation on preferential attachment graphs with fixed out-degree

Zenodo: [doi:10.5281/zenodo.25565394](https://doi.org/10.5281/zenodo.25565394) (all versions).

Yitzchak Shmalo

Vertices arrive one at a time. Each brings m ≥ 2 edges and attaches them to earlier vertices with probability proportional to degree
plus δ, where δ > 0. Every edge is then kept with probability p. Hazra, van der Hofstad and Ray found the critical value p_c. The paper
finds the order of the j-th largest component, for every fixed j, for sequences p_n → p_c up to the upper end of the critical window.

- If (p_n - p_c)(log n)² stays in a compact subset of (-∞, λ), for an explicit constant λ, the order is √n / log n.
- If p_n = p_c + λ/(log n)² + O((log n)⁻³), the order is √n.
- If p_n → p_c from below and (p_c - p_n)(log n)² → ∞, the order is κ n^(1/2 - κ) for an explicit κ = κ(p_n).
- One formula covers these cases and the sequences between them.

This answers the question on critical component sizes and the width of the window in Open Problem 4.4 of R. van der Hofstad's
[Saint-Flour notes](https://rhofstad.win.tue.nl/SaintFlour_SPoRG_fin_Saint_Flour.pdf). J. Jorritsma, P. Maillard and P. Mörters proved
the corresponding result for the largest component in [graphs with independent edges](https://arxiv.org/abs/2512.18937). The upper bound
inside the window is from the author's [earlier paper](https://doi.org/10.5281/zenodo.24985172).

The paper is `paper/main.pdf`, with source `paper/main.tex`. The table in Section 6 comes from

    python code/window.py 100

which needs only the Python standard library. Its output is `data/window.txt`.
