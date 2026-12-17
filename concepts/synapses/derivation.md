# Mathematical Derivation: Synaptic Summation, Reversal-Potential Logic, and Quantal Mean

- **Concept ID:** `neuroscience.fundamentals.synapses` | **Version:** `0.1.0`
- **Voltage Sign Convention:** $V_m = V_{\mathrm{in}} - V_{\mathrm{out}}$; inward positive-ion current is negative ($I_{\mathrm{syn}} < 0$) and depolarizes the membrane because $C_m \frac{dV_m}{dt} = -I_{\mathrm{syn}}$ for an isolated active conductance.

## 1. Ohmic Synaptic Current and Reversal-Potential Classification

### Assumptions
Single-compartment isopotential postsynaptic patch with passive resting potential $V_{\mathrm{rest}}$, firing threshold $V_{\mathrm{th}}$ ($V_{\mathrm{rest}} < V_{\mathrm{th}}$), leak conductance $g_L > 0$, and ligand-gated synaptic conductance $g_{\mathrm{syn}}(t) \ge 0$ with constant reversal potential $E_{\mathrm{rev}}$ [@dayan2001theoretical; @gerstner2014neuronal].

### Derivation of Postsynaptic Regimes
Under the ohmic channel model, $I_{\mathrm{syn}}(t) = g_{\mathrm{syn}}(t)(V_m - E_{\mathrm{rev}})$. Balancing synaptic and leak currents at steady state ($g_L(V_m - V_{\mathrm{rest}}) + g_{\mathrm{syn}}(V_m - E_{\mathrm{rev}}) = 0$) yields the conductance-weighted mean:
$$V_m^* = \frac{g_L V_{\mathrm{rest}} + g_{\mathrm{syn}} E_{\mathrm{rev}}}{g_L + g_{\mathrm{syn}}}$$
Because $g_L, g_{\mathrm{syn}} > 0$, $V_m^*$ lies strictly between $V_{\mathrm{rest}}$ and $E_{\mathrm{rev}}$:
1. If $E_{\mathrm{rev}} > V_{\mathrm{th}}$, sufficiently large $g_{\mathrm{syn}}$ drives $V_m^*$ past threshold (**excitatory depolarizing**).
2. If $E_{\mathrm{rev}} < V_{\mathrm{rest}}$, $V_m^* < V_{\mathrm{rest}}$ (**inhibitory hyperpolarizing**).
3. If $V_{\mathrm{rest}} \le E_{\mathrm{rev}} \le V_{\mathrm{th}}$, $V_m^*$ remains bounded at or below $V_{\mathrm{th}}$ while increasing total conductance $g_L + g_{\mathrm{syn}}$, divisively attenuating concurrent excitatory currents (**shunting / subthreshold inhibition**) [@gerstner2014neuronal].

## 2. Linear Spatial Summation and Discrete-Time Leaky Temporal Summation
In the small-conductance limit ($g_{\mathrm{syn}} \ll g_L$), postsynaptic deflections superpose approximately linearly, motivating the dimensionless spatial sum $S = \sum_{i=1}^{n} w_i x_i$ (where $w_i > 0$ denotes synthetic excitation, $w_i < 0$ synthetic inhibition, and equal opposite pairs cancel to 0).

Discretizing a passive RC membrane $\tau_m \frac{du}{dt} = -u + I(t)$ over step $\Delta t > 0$ defines the exponential decay factor $\lambda = e^{-\Delta t / \tau_m} \in [0, 1)$ and the difference equation $u_t = \lambda u_{t-1} + I_t$ ($t = 1, \dots, T$). Unrolling recursively from $u_0$ yields:
$$u_t = \lambda^t u_0 + \sum_{k=1}^{t} \lambda^{t-k} I_k$$
For constant input $I_k = I$ and $u_0 = 0$, the finite geometric series gives:
$$u_t = I \frac{1 - \lambda^t}{1 - \lambda} \xrightarrow{t \to \infty} \frac{I}{1 - \lambda}$$
For $I = 1.0, \lambda = 0.5$: $u_1 = 1.0$, $u_2 = 1.5$, $u_3 = 1.75$, $u_4 = 1.875$, converging toward 2.0. At the memoryless boundary $\lambda = 0$, $u_t = I_t$ (no temporal summation).

## 3. Elementary Binomial Mean Quantal Content
Modeling $N$ independent, identical release sites with vesicular release probability $p_r \in [0, 1]$ defines $K \sim \mathrm{Binomial}(N, p_r)$ with mean quantal content $m = \mathbb{E}[K] = N p_r$ [@delcastillo1954quantal].

## 4. Scientific Limitations
Linear spatial and temporal summation breaks down under strong conductance shunting, NMDA voltage-dependent nonlinearity, active dendritic spikes, heterogeneous release sites, and vesicle depletion [@magee2000dendritic; @stuart2015dendritic; @sudhof2013release]. Supporting references: `@delcastillo1954quantal`, `@dayan2001theoretical`, `@gerstner2014neuronal`, `@magee2000dendritic`, `@stuart2015dendritic`, `@sudhof2013release`.
