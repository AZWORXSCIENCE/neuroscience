# Neural Signaling

## 1. Concept Identity and Version
- **Canonical Concept ID:** `neuroscience.fundamentals.neural-signaling`
- **Title:** Neural Signaling
- **Domain:** Neuroscience (`intermediate`)
- **Version:** `0.1.0` | **Core Schema:** `1.2.0` | **Validation Level:** `L0` | **License:** `NOASSERTION`
- **Prerequisites:** `neuroscience.fundamentals.membrane-potential`, `neuroscience.fundamentals.synapses`

## 2. Scientific Introduction
Neurons communicate over short dendritic arbors and long axonal tracts by combining **graded electrical potentials**, regenerative **action potentials** (spikes), and chemical or electrical synaptic signaling [@purves2001neuroscience; @kandel2021principles]. Because intracellular cytoplasm has substantial axial resistance and membranes leak current, passive voltage deflections decay rapidly with distance; action potentials overcome this constraint by actively regenerating a brief (~1 ms) voltage excursion along the axon [@hodgkin1952quantitative; @huxley1949saltatory].

## 3. Learning Objectives
1. Distinguish **graded potentials** (receptor potentials, EPSPs/IPSPs), **action potentials**, and **population-level activity**.
2. Explain threshold, depolarization, overshoot, repolarization, afterhyperpolarization, and absolute vs. relative refractory periods via voltage-dependent ion-channel behavior.
3. Explain why active axonal conduction differs fundamentally from electron drift in metallic wires, and how myelination enables **saltatory conduction**.
4. Differentiate signal amplitude from firing frequency (**rate coding**) and temporal spike patterns while accounting for **neural variability**.
5. Compare conductance-based Hodgkin-Huxley biophysics with dimensionless discrete-time leaky integrate-and-fire (LIF) abstractions and specify which physiological details are omitted.

## 4. Cellular Foundations
In most mammalian central neurons, action potentials initiate in the **axon initial segment (AIS)**—typically 30–50 µm from the soma in pyramidal neurons—where ankyrin-G concentrates voltage-gated Na+ channels (~30-fold) and establishes a lower local firing threshold (typically −55 mV to −40 mV) [@leterrier2018ais; @bean2007action]. Voltage-gated channels are macromolecular pores whose opening, closing, and inactivation depend steeply on transmembrane voltage [@alberts2002mboc; @hille2001ionchannels].

## 5. Biological Definitions
A **graded potential** is a local, variable-amplitude shift in $V_m$ (such as an EPSP, IPSP, or sensory receptor potential) whose magnitude scales with stimulus intensity and decays electrotonically with distance [@purves2001neuroscience]. An **action potential (spike)** is a brief, regenerative reversal of $V_m$ triggered once depolarization reaches **threshold**; under constant ionic gradients and uniform membrane excitability, it follows an **all-or-none** principle in which amplitude does not scale continuously with suprathreshold stimulus strength [@hodgkin1952quantitative; @adrian1926impulses].

An idealized action potential unfolds in distinct phases: (1) **depolarization / upstroke**, where regenerative activation of voltage-dependent Na+ channels drives rapid inward current toward $E_{\mathrm{Na}}$ (commonly overshooting 0 mV); (2) **repolarization / falling phase**, driven by rapid Na+ channel inactivation paired with delayed outward K+ channel activation; and (3) **afterhyperpolarization / undershoot**, where lingering K+ conductance briefly pulls $V_m$ negative to $V_{\mathrm{rest}}$ toward $E_{\mathrm{K}}$ [@hodgkin1952quantitative; @bean2007action]. During the **absolute refractory period**, Na+ channel inactivation prevents re-excitation, enforcing **unidirectional propagation** and bounding maximum firing rate; during the **relative refractory period**, partial Na+ recovery and residual K+ conductance require stronger depolarization to elicit a subsequent spike [@purves2001neuroscience; @kandel2021principles].

## 6. Relevant Mechanisms
### Active Axonal Propagation and Saltatory Conduction
An action potential is **not** an ordinary electrical current of drifting electrons moving through a copper wire. Instead, inward Na+ current at an active membrane patch spreads locally as axial ionic current inside the cytoplasm, depolarizing the adjacent membrane patch past threshold and regenerating a fresh spike—traveling at meters to tens of meters per second (e.g., 18.8 m/s calculated for the unmyelinated squid giant axon in Hodgkin and Huxley's 1952 model), orders of magnitude slower than electromagnetic propagation in metallic conductors [@hodgkin1952quantitative; @bear2016exploring]. In **myelinated axons**, glial myelin increases transverse membrane resistance ($r_m$) and reduces internodal capacitance ($c_m$), lengthening the passive **electrotonic length constant** $\lambda_c = \sqrt{r_m / r_a}$ so axial current depolarizes the next **node of Ranvier** rapidly. Regeneration jumps between nodes (**saltatory conduction**), increasing velocity while minimizing the total Na+ and K+ fluxes that Na+/K+-ATPase pumps must later restore [@huxley1949saltatory; @rasband2021nodes].

### Frequency Coding, Temporal Patterns, and Neural Variability
Because propagated spikes have stereotyped amplitude under steady conditions, stimulus intensity is commonly encoded by **firing frequency** (rate coding) alongside **temporal patterns** such as interspike intervals (ISIs), bursts (rapid spike clusters with ISIs under ~5 ms), and response latency [@adrian1926impulses; @bean2007action; @dayan2001theoretical]. Real nervous systems exhibit substantial **neural variability** caused by stochastic single-channel gating, probabilistic synaptic release, and fluctuating network background input [@faisal2008noise; @gerstner2014neuronal]. Individual graded potentials, discrete action potential events, and **population-level activity** averaged across ensembles represent distinct biological scales [@dayan2001theoretical].

## 7. Mathematical Descriptions
- **Conductance-Based Hodgkin-Huxley Current Balance (space-clamped patch):**
$$C_m \frac{dV_m}{dt} = I_{\mathrm{ext}} - g_{\mathrm{Na}}(V_m,t)(V_m - E_{\mathrm{Na}}) - g_{\mathrm{K}}(V_m,t)(V_m - E_{\mathrm{K}}) - g_L(V_m - E_L)$$
where $g_{\mathrm{Na}} = \bar{g}_{\mathrm{Na}} m^3 h$ and $g_{\mathrm{K}} = \bar{g}_{\mathrm{K}} n^4$ evolve via voltage-dependent gating ODEs [@hodgkin1952quantitative].
- **Dimensionless Discrete-Time Leaky Integrate-and-Fire (LIF) Abstraction:**
$$v_t^{\mathrm{cand}} = v_{\mathrm{rest}} + \alpha(v_{t-1} - v_{\mathrm{rest}}) + I_t; \qquad \text{if } v_t^{\mathrm{cand}} \ge \theta \implies s_t = 1,\ v_t \leftarrow v_{\mathrm{reset}}$$
with leak factor $\alpha \in [0, 1)$ and optional discrete absolute refractory counter $r_{\mathrm{abs}} \ge 0$ [@abbott1999lapicque; @gerstner2014neuronal].
- **Mean Firing Rate and Passive Cable Length Constant:** $r = N_{\mathrm{spikes}} / T$ and $\lambda_c = \sqrt{r_m / r_a}$.

## 8. Scientific Models
Conductance-based models (Hodgkin-Huxley and multi-channel mammalian models) represent ionic currents and spike trajectories explicitly [@hodgkin1952quantitative; @bean2007action]. Integrate-and-fire abstractions (originating with Lapicque in 1907) omit explicit channel gating and spike waveforms to isolate subthreshold integration, threshold crossing, reset, refractoriness, and rate coding cleanly [@abbott1999lapicque; @gerstner2014neuronal].

## 9. Worked Examples
In the dimensionless LIF model ($v_{\mathrm{rest}} = v_{\mathrm{reset}} = 0$, $\alpha = 0.5$, $\theta = 1.0$, $r_{\mathrm{abs}} = 0$), synthetic inputs $I = [0.6, 0.6, 0.6, 0.6]$ evolve as $t=1 \to 0.6$ (no spike), $t=2 \to 0.5(0.6)+0.6 = 0.9$ (no spike), $t=3 \to 0.5(0.9)+0.6 = 1.05 \ge 1.0$ (spike = 1, reset to 0.0), and $t=4 \to 0.6$, yielding a firing rate of 0.25 spikes/step. Adding `refractory_steps = 1` over 10 steps demonstrates monotonic frequency coding: constant drive $I = 0.4$ yields 0 spikes, $I = 0.7$ yields 3 spikes (0.3/step), and $I = 1.2$ yields 5 spikes (0.5/step, saturating at $1/(r_{\mathrm{abs}} + 1) = 0.5$). For passive cable scaling, quadrupling $r_m$ from 16 to 64 Ω·m at fixed $r_a = 4$ Ω/m doubles $\lambda_c$ from 2.0 m to 4.0 m.

## 10. Biological Assumptions
All-or-none stereotypy holds approximately under stable ionic concentrations and low firing rates; the dimensionless LIF model assumes a sharp fixed threshold and instantaneous spike reset; $\lambda_c = \sqrt{r_m/r_a}$ assumes a steady-state uniform passive cylinder.

## 11. Scientific Evidence
Adrian and Zotterman (1926) linked sensory stimulus strength to action potential frequency in single sensory nerve fibers [@adrian1926impulses]. Huxley and Stämpfli (1949) provided direct electrophysiological evidence for saltatory conduction in isolated myelinated frog nerve fibers [@huxley1949saltatory]. Hodgkin and Huxley (1952) reconstructed squid giant axon spikes and conduction velocity (18.8 m/s) from voltage-clamp conductances [@hodgkin1952quantitative]. Mammalian brain-slice studies reveal over a dozen voltage-dependent channel families underlying diverse firing patterns such as bursting and spike-frequency adaptation [@bean2007action].

## 12. Common Misconceptions
First, action potentials do not travel like electric current in metallic wires; they are self-regenerating transmembrane ionic waves [@purves2001neuroscience; @kandel2021principles]. Second, stronger suprathreshold stimuli generally increase firing frequency and recruit additional fibers rather than making individual action potentials taller [@adrian1926impulses]. Third, mammalian central neurons do not rely solely on the two squid Hodgkin-Huxley voltage-gated conductances [@bean2007action].

## 13. Model Limitations
Dimensionless LIF equations omit voltage-gated channel kinetics ($m, h, n$), spike upstroke and repolarization waveforms, relative refractory gradations, dynamic thresholds, spike-frequency adaptation, bursting, active dendritic spikes, stochastic channel noise, and spatial propagation [@gerstner2014neuronal; @bean2007action; @faisal2008noise].

## 14. Relationships to Other Scientific Disciplines
Neural signaling bridges **Membrane Potential** and **Synapses** to **Biological Neural Networks**, drawing on **Physics** (RC circuits, cable theory, nonlinear dynamics) and **Mathematics** (differential equations, discrete difference maps, point processes).

## 15. Inline Scientific Citation Keys
`kandel2021principles`, `purves2001neuroscience`, `augustine2023neuroscience`, `bear2016exploring`, `alberts2002mboc`, `hille2001ionchannels`, `dayan2001theoretical`, `gerstner2014neuronal`, `mitocw901`, `leterrier2018ais`, `rasband2021nodes`, `hodgkin1949katz`, `hodgkin1952quantitative`, `huxley1949saltatory`, `bean2007action`, `abbott1999lapicque`, `adrian1926impulses`, `faisal2008noise`.

## 16. Summary
Neural signaling integrates local graded potentials with threshold-triggered, regenerative action potentials conducted actively—and in myelinated fibers, saltatorily—along axons. Conductance-based models capture ionic channel dynamics, while dimensionless LIF abstractions clearly illustrate integration, threshold firing, refractoriness, and rate coding while omitting biophysical channel kinetics.
