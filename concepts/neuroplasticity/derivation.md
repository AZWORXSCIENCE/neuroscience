# Mathematical Derivation: Instability of Unconstrained Hebbian Learning and Stabilized Plasticity Rules

- **Concept ID:** `neuroscience.fundamentals.neuroplasticity` | **Version:** `0.1.0`
- **Units:** All synthetic weights $w_i$, activities $x_i, y$, learning rate $\eta$, decay $\gamma$, and bounds are **dimensionless** abstract quantities.

## 1. Proof of Exponential Runaway in Unconstrained Hebbian Learning
Consider a linear unit $y(t) = w(t) x(t)$ with constant nonzero input $x(t) = x \neq 0$, initial weight $w(0) > 0$, and unconstrained Hebbian rule $\Delta w(t) = \eta x y(t)$ ($\eta > 0$) [@hebb1949organization; @dayan2001theoretical]:
$$w(t+1) = w(t) + \eta x^2 w(t) = \left(1 + \eta x^2\right) w(t) \implies w(t) = w(0)\left(1 + \eta x^2\right)^t \xrightarrow{t \to \infty} +\infty$$
For $w(0) = 0.5, x = 1, \eta = 0.2$: $w(5) = 1.2442$ and $w(20) = 19.1688$, diverging without bound. Biological synapses therefore require stabilizing mechanisms.

## 2. Bounded Leaky Hebbian Update
Adding fractional decay $\gamma \in [0, 1]$ and hard bounds $[w_{\min}, w_{\max}]$ ($w_{\min} \le w_{\max}$) gives:
$$w_i(t+1) = \mathrm{clip}\!\left((1 - \gamma) w_i(t) + \eta x_i(t) y(t),\; w_{\min},\; w_{\max}\right)$$
Every update maps into $[w_{\min}, w_{\max}]^n$ by construction. Under constant interior co-activation $x_i y = c$ and $\gamma > 0$, the equilibrium weight is $w_i^* = \eta c / \gamma$.

## 3. Derivation of Oja's Normalized Hebbian Rule
Suppose a linear neuron ($y = \sum_{j=1}^n w_j x_j$) applies a Hebbian increment followed by Euclidean renormalization to unit length $\|\mathbf{w}\|_2 = 1$ [@oja1982simplified]:
$$w_i(t+1) = \frac{w_i(t) + \eta x_i y}{\left(\sum_{j=1}^n \left(w_j(t) + \eta x_j y\right)^2\right)^{1/2}}$$
Expanding the denominator to first order in small $\eta > 0$ using $\|\mathbf{w}(t)\|_2^2 = 1$ and $\sum_j w_j x_j = y$ yields $\sum_j (w_j + \eta x_j y)^2 = 1 + 2\eta y^2 + O(\eta^2)$. Applying $(1 + 2\eta y^2)^{-1/2} = 1 - \eta y^2 + O(\eta^2)$ and neglecting $O(\eta^2)$ terms gives **Oja's rule**:
$$\Delta w_i = \eta\left(x_i y - y^2 w_i\right)$$
At aligned unit-norm state $\mathbf{w} = [1, 0]^T$, $\mathbf{x} = [1, 0]^T$: $y = 1$ and $\Delta \mathbf{w} = [1 - 1, 0 - 0]^T = \mathbf{0}$ (exact fixed point). Oja (1982) proved that under stationary input covariance $C$, $\mathbf{w}$ converges toward the principal unit eigenvector of $C$ [@oja1982simplified].

## 4. Ratio-Preservation Proof for Multiplicative Homeostatic Scaling
For strictly positive $r_{\mathrm{obs}}, r_{\mathrm{target}}$ and bounds $0 < s_{\min} \le s_{\max}$, define $s = \mathrm{clip}(r_{\mathrm{target}}/r_{\mathrm{obs}}, s_{\min}, s_{\max}) > 0$ and $w_i' = s w_i$ [@turrigiano2012homeostatic]. For any two synapses $i, j$ with $w_j \neq 0$:
$$\frac{w_i'}{w_j'} = \frac{s w_i}{s w_j} = \frac{w_i}{w_j}$$
Relative synaptic strengths remain strictly invariant while overall gain adjusts toward target firing rate.

## 5. Limitations and Supporting References
These rate-based rules omit spike-timing causality (STDP), intracellular Ca2+ and kinase/phosphatase cascades, synapse-type specificity, and metaplasticity [@citri2008synaptic; @turrigiano2012homeostatic; @gerstner2014neuronal]. References: `@hebb1949organization`, `@oja1982simplified`, `@turrigiano2012homeostatic`, `@dayan2001theoretical`, `@gerstner2014neuronal`, `@citri2008synaptic`.
