# Mathematical Derivation: From Conductance Balance to Discrete LIF and Passive Cable Scaling

- **Concept ID:** `neuroscience.fundamentals.neural-signaling` | **Version:** `0.1.0`
- **Voltage Sign Convention:** $V_m = V_{\mathrm{in}} - V_{\mathrm{out}}$; outward ionic currents positive ($I_{\mathrm{ion}} > 0$).

## 1. Space-Clamped Hodgkin-Huxley Current Balance
By Kirchhoff's current law across an isopotential membrane patch with capacitance $C_m$ and parallel ionic conductances (Na+, K+, passive leak $L$) [@hodgkin1952quantitative]:
$$C_m \frac{dV_m}{dt} + I_{\mathrm{Na}} + I_{\mathrm{K}} + I_L = I_{\mathrm{ext}}$$
Substituting ohmic branch laws $I_S = g_S(V_m, t)(V_m - E_S)$ gives:
$$C_m \frac{dV_m}{dt} = I_{\mathrm{ext}} - \bar{g}_{\mathrm{Na}} m^3 h (V_m - E_{\mathrm{Na}}) - \bar{g}_{\mathrm{K}} n^4 (V_m - E_{\mathrm{K}}) - g_L (V_m - E_L)$$
where dimensionless gating variables $m, h, n \in [0, 1]$ satisfy voltage-dependent first-order kinetics $\frac{dx}{dt} = \alpha_x(V_m)(1-x) - \beta_x(V_m)x$.

## 2. Reduction to Dimensionless Discrete-Time LIF Model
Assuming subthreshold active conductances are negligible reduces membrane evolution to a passive RC equation with time constant $\tau_m = C_m / g_L$, resting level $V_{\mathrm{rest}} = E_L$, and constant drive over step $\Delta t > 0$ [@abbott1999lapicque; @gerstner2014neuronal]:
$$\tau_m \frac{dV}{dt} = -(V - V_{\mathrm{rest}}) + R_m I_{\mathrm{ext}}(t)$$
Integrating exactly across $[t-\Delta t, t]$ defines $\alpha = e^{-\Delta t / \tau_m} \in [0, 1)$, absorbed dimensionless step input $I_t$, and dimensionless candidate potential:
$$v_t^{\mathrm{cand}} = v_{\mathrm{rest}} + \alpha(v_{t-1} - v_{\mathrm{rest}}) + I_t$$
Appending explicit threshold $\theta > \max(v_{\mathrm{rest}}, v_{\mathrm{reset}})$ and discrete absolute refractory counter $r_{\mathrm{abs}} \ge 0$ produces two exact analytical bounds:
1. **Constant-input subthreshold steady state ($v_{\mathrm{rest}}=0$):** $v^* = I / (1 - \alpha)$, so firing occurs if and only if $I \ge \theta(1 - \alpha)$ (e.g., for $\alpha = 0.5, \theta = 1.0$, critical drive is 0.5, explaining why $I = 0.4$ never fires whereas $I = 0.6$ fires).
2. **Refractory firing-rate ceiling:** Because each spike enforces $r_{\mathrm{abs}}$ silent steps, long-run firing rate is strictly bounded above by $r_{\max} = 1 / (r_{\mathrm{abs}} + 1)$ spikes/step (e.g., 0.5 spikes/step for $r_{\mathrm{abs}} = 1$).

## 3. Spike-Count Firing Rate and Interspike Intervals (ISIs)
For binary spike sequence $(s_0, \dots, s_{M-1}) \in \{0, 1\}^M$ with positive bin duration $\Delta t$, total window is $T = M\Delta t$, spike indices are $k_1 < k_2 < \dots < k_N$, mean firing rate is $r = N / T$ (Hz), and successive ISIs are $\mathrm{ISI}_j = (k_{j+1} - k_j)\Delta t$ (s) [@dayan2001theoretical].

## 4. Steady-State Passive Cable Length Constant
In a uniform passive cylindrical fiber with transverse membrane resistance per unit length $r_m$ (Ω·m) and intracellular axial resistance per unit length $r_a$ (Ω/m), steady-state voltage deflection $u(x)$ satisfies [@dayan2001theoretical; @gerstner2014neuronal]:
$$\lambda_c^2 \frac{d^2 u}{dx^2} = u(x), \qquad \lambda_c = \sqrt{\frac{r_m}{r_a}}$$
Dimensional check: $\sqrt{(\Omega\cdot\text{m})/(\Omega\cdot\text{m}^{-1})} = \text{m}$. In a semi-infinite passive cable, $u(x) = u_0 e^{-x/\lambda_c}$; quadrupling $r_m$ exactly doubles $\lambda_c$.

## 5. Limitations and Supporting References
LIF omits channel gating kinetics, spike waveforms, relative refractory gradations, adaptation, and stochastic channel noise; passive cable $\lambda_c$ omits active nodal regeneration [@hodgkin1952quantitative; @bean2007action; @gerstner2014neuronal; @faisal2008noise]. References: `@hodgkin1952quantitative`, `@huxley1949saltatory`, `@abbott1999lapicque`, `@adrian1926impulses`, `@bean2007action`, `@dayan2001theoretical`, `@gerstner2014neuronal`, `@faisal2008noise`.
