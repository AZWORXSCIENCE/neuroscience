# Mathematical Derivation: Electrochemical Equilibrium, GHK Voltage, and Membrane Capacitance

- **Concept ID:** `neuroscience.fundamentals.membrane-potential` | **Version:** `0.1.0`
- **Voltage Sign Convention:** $V_m = V_{\mathrm{in}} - V_{\mathrm{out}}$, with extracellular potential referenced to 0 V.
- **Physical Constants (SI 2019 exact):** $R = 8.314462618153...\ \text{J mol}^{-1}\text{K}^{-1}$, $F = 96485.33212331...\ \text{C mol}^{-1}$ [@bipm2019si].

## 1. Derivation of the Single-Ion Nernst Equilibrium Potential

### Starting Assumptions
1. Two well-mixed ideal dilute aqueous compartments (intracellular `in`, extracellular `out`) at uniform absolute temperature $T > 0$ K, separated by a membrane selectively permeable to a single ion species of signed integer valence $z \neq 0$.
2. Thermodynamic activities are approximated by molar concentrations ($a \approx [\mathrm{ion}]$).
3. Thermodynamic equilibrium holds (zero net transmembrane flux for the ion species).

### Step-by-Step Transformation
The molar electrochemical potential of an ion in compartment $k \in \{\mathrm{in}, \mathrm{out}\}$ combines its chemical potential and electrostatic energy per mole [@nernst1889elektromotorische; @hille2001ionchannels]:
$$\tilde{\mu}_k = \mu^\circ + RT \ln[\mathrm{ion}]_k + z F V_k$$
Setting $\tilde{\mu}_{\mathrm{in}} = \tilde{\mu}_{\mathrm{out}}$ at equilibrium, cancelling $\mu^\circ$, and collecting potential terms on the left and logarithmic concentration terms on the right gives:
$$z F (V_{\mathrm{in}} - V_{\mathrm{out}}) = RT \left(\ln[\mathrm{ion}]_{\mathrm{out}} - \ln[\mathrm{ion}]_{\mathrm{in}}\right) = RT \ln\left(\frac{[\mathrm{ion}]_{\mathrm{out}}}{[\mathrm{ion}]_{\mathrm{in}}}\right)$$
Substituting $E_{\mathrm{ion}} = V_{\mathrm{in}} - V_{\mathrm{out}}$ and dividing by $zF \neq 0$ yields the **Nernst equation**:
$$E_{\mathrm{ion}} = \frac{RT}{zF}\ln\left(\frac{[\mathrm{ion}]_{\mathrm{out}}}{[\mathrm{ion}]_{\mathrm{in}}}\right)$$

### Dimensional Verification and Decade Slope
Units check: $(\text{J mol}^{-1}\text{K}^{-1})(\text{K}) / (\text{C mol}^{-1}) = \text{J/C} = \text{V}$. Converting to $\log_{10}$ via $\ln(10)$ yields 59.159350 mV/decade at 298.15 K (25 °C) and 61.540407 mV/decade at 310.15 K (37 °C). When $[\mathrm{ion}]_{\mathrm{out}} = [\mathrm{ion}]_{\mathrm{in}}$, $\ln(1) = 0 \implies E_{\mathrm{ion}} = 0$ V identically.

## 2. Monovalent Goldman-Hodgkin-Katz (GHK) Voltage Equation

### Constant-Field Zero-Net-Current Derivation
Under the constant-field approximation across a homogeneous membrane of thickness $d$ ($dV/dx = -V_m/d$), integrating the one-dimensional Nernst-Planck electrodiffusion equation for monovalent ion $S$ ($z_S \in \{+1, -1\}$) gives the GHK current density [@goldman1943potential; @hodgkin1949katz; @hille2001ionchannels]:
$$J_S = P_S z_S^2 \frac{F^2 V_m}{RT} \frac{[S]_{\mathrm{in}} - [S]_{\mathrm{out}}\exp(-z_S F V_m / RT)}{1 - \exp(-z_S F V_m / RT)}$$
Imposing zero net passive steady-state ionic current ($J_{\mathrm{K}} + J_{\mathrm{Na}} + J_{\mathrm{Cl}} = 0$) with $z_{\mathrm{K}} = z_{\mathrm{Na}} = +1$ and $z_{\mathrm{Cl}} = -1$, and multiplying the Cl- fraction top and bottom by $-\exp(-FV_m/RT)$ to align denominators, yields:
$$\left(P_{\mathrm{K}}[\mathrm{K}^+]_{\mathrm{in}} + P_{\mathrm{Na}}[\mathrm{Na}^+]_{\mathrm{in}} + P_{\mathrm{Cl}}[\mathrm{Cl}^-]_{\mathrm{out}}\right) - \left(P_{\mathrm{K}}[\mathrm{K}^+]_{\mathrm{out}} + P_{\mathrm{Na}}[\mathrm{Na}^+]_{\mathrm{out}} + P_{\mathrm{Cl}}[\mathrm{Cl}^-]_{\mathrm{in}}\right) e^{-FV_m/(RT)} = 0$$
Solving for $e^{FV_m/(RT)}$ and taking the natural logarithm yields:
$$V_m = \frac{RT}{F}\ln\left(\frac{P_{\mathrm{K}}[\mathrm{K}^+]_{\mathrm{out}} + P_{\mathrm{Na}}[\mathrm{Na}^+]_{\mathrm{out}} + P_{\mathrm{Cl}}[\mathrm{Cl}^-]_{\mathrm{in}}}{P_{\mathrm{K}}[\mathrm{K}^+]_{\mathrm{in}} + P_{\mathrm{Na}}[\mathrm{Na}^+]_{\mathrm{in}} + P_{\mathrm{Cl}}[\mathrm{Cl}^-]_{\mathrm{out}}}\right)$$
Two mathematical invariants follow directly: (1) setting $P_{\mathrm{Na}} = P_{\mathrm{Cl}} = 0$ and $P_{\mathrm{K}} > 0$ reduces GHK identically to the K+ Nernst potential, and (2) multiplying all permeabilities by any positive constant $c > 0$ leaves $V_m$ invariant.

## 3. Membrane Capacitance and Microscopic Ion-Movement Calculation
Consider an idealized spherical cell of radius 10 µm ($10^{-5}$ m) with specific membrane capacitance 1.0 µF/cm² (0.01 F/m²) [@gentet2000capacitance; @hille2001ionchannels]:
- Surface area $A = 4\pi r^2 = 1.256637 \times 10^{-9}$ m² and total capacitance $C_m = c_m A = 12.566371$ pF.
- Magnitude of charge separated at $V_m = -0.070$ V: $|Q| = C_m |V_m| = 8.796459 \times 10^{-13}$ C, equivalent to $n = |Q|/F = 9.116888 \times 10^{-18}$ mol of monovalent ions.
- Total bulk intracellular K+ at 140 mM (0.140 mol/L) inside volume $\mathcal{V} = \frac{4}{3}\pi r^3 = 4.188790 \times 10^{-12}$ L is $5.864306 \times 10^{-13}$ mol.
- Fractional bulk K+ displaced: $9.116888 \times 10^{-18} / 5.864306 \times 10^{-13} = 1.554640 \times 10^{-5}$ (0.001555%).

## 4. Limitations and Supporting References
Constant-field electrodiffusion neglects single-file selectivity-filter saturation, non-ideal ionic activities, direct electrogenic Na+/K+-ATPase current, divalent ions, and time-varying channel conductances [@alberts2002mboc; @hille2001ionchannels; @clausen2017nakatpase]. References: `@bipm2019si`, `@nernst1889elektromotorische`, `@goldman1943potential`, `@hodgkin1949katz`, `@hille2001ionchannels`, `@gentet2000capacitance`, `@clausen2017nakatpase`, `@dayan2001theoretical`.
