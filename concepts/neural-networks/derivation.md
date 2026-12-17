# Mathematical Reasoning: Directed Connectivity Matrices and Discrete Threshold-Network Dynamics

- **Concept ID:** `neuroscience.fundamentals.neural-networks` | **Version:** `0.1.0`
- **Indexing Convention:** $W_{ij} \in \mathbb{R}$ denotes the dimensionless directed connection weight **from presynaptic node $j$ to postsynaptic node $i$** ($j \to i$), ensuring standard matrix-vector multiplication $\mathbf{h}(t) = W\mathbf{x}(t) + \mathbf{b}$.

## 1. Directed Graph Representation and Motif Characterization
Let $G = (V, E)$ be a finite directed graph with $N \in \{1, \dots, 20\}$ abstract units and signed weight matrix $W \in \mathbb{R}^{N \times N}$. Define binary adjacency $A_{ij} = 1$ if $W_{ij} \neq 0$, else $0$. Row sums $k_i^{\mathrm{in}} = \sum_{j=1}^N A_{ij}$ identify convergent targets ($k_i^{\mathrm{in}} \ge 2$), while column sums $k_j^{\mathrm{out}} = \sum_{i=1}^N A_{ij}$ identify divergent sources ($k_j^{\mathrm{out}} \ge 2$). Signed edge counts partition links into excitatory ($W_{ij} > 0$) and inhibitory ($W_{ij} < 0$). A network is **recurrent** if and only if $G$ contains at least one directed cycle, detected deterministically in $O(N + |E|)$ time via three-color depth-first search; otherwise $G$ is acyclic (**feedforward**).

## 2. Synchronous McCulloch-Pitts Threshold Dynamics and Boundedness
Given binary state $\mathbf{x}(t) \in \{0, 1\}^N$, threshold vector $\boldsymbol{\theta} \in \mathbb{R}^N$, and external drive $\mathbf{b} \in \mathbb{R}^N$ [@mcculloch1943logical]:
$$h_i(t) = \sum_{j=1}^{N} W_{ij} x_j(t) + b_i, \qquad x_i(t+1) = H\left(h_i(t) - \theta_i\right)$$
Because $\{0, 1\}^N$ has finite cardinality $2^N$ and the synchronous map is deterministic, every trajectory is strictly bounded (population activity $\rho(t) \in [0, 1]$) and must enter either a **fixed point** ($\mathbf{x}(t+1) = \mathbf{x}(t)$) or a **periodic cycle** of period $p \le 2^N$.

## 3. Hand-Verified Toy Network Trajectories
1. **Feedforward Chain ($0 \to 1 \to 2$):** Strictly lower-triangular $W$ ($W_{10}=1, W_{21}=1$, nilpotent $W^3 = 0$) maps `[1, 0, 0] -> [0, 1, 0] -> [0, 0, 1] -> [0, 0, 0]` for $\boldsymbol{\theta} = [0.5, 0.5, 0.5]^T$.
2. **Recurrent 2-Cycle ($0 \leftrightarrow 1$):** Permutation matrix $W$ ($W_{01}=1, W_{10}=1$, $W^2 = I$) maps `[1, 0] -> [0, 1] -> [1, 0]` indefinitely with constant $\rho(t) = 0.5$.
3. **E/I Cancellation:** With $W_{20}=+1, W_{21}=-1$, $\mathbf{x}(0) = [1, 1, 0]^T$ yields $h_2(0) = 1 - 1 = 0 < 0.5 \implies x_2(1) = 0$.

## 4. Scientific Limitations and Supporting References
Discrete binary state transitions omit continuous spike timing, stochastic release, dendritic nonlinearities, conduction lags, neuromodulation, and biological cell-type specialization [@luo2021architectures; @bullmore2009complex; @zador2019critique; @beniaguev2021single]. References: `@mcculloch1943logical`, `@dayan2001theoretical`, `@gerstner2014neuronal`, `@luo2021architectures`, `@bullmore2009complex`, `@zador2019critique`, `@beniaguev2021single`.
