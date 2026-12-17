# Membrane Potential

## 1. Concept Identity and Version
- **Canonical Concept ID:** `neuroscience.fundamentals.membrane-potential`
- **Title:** Membrane Potential
- **Domain:** Neuroscience (`beginner`)
- **Version:** `0.1.0` | **Core Schema:** `1.2.0` | **Validation Level:** `L0` | **License:** `NOASSERTION`
- **Prerequisites:** `neuroscience.fundamentals.neuron-structure`, `biology.cell.membrane-transport`

## 2. Scientific Introduction
Every living neuron maintains an electrical voltage across its plasma membrane—the **membrane potential** ($V_m$)—typically between −40 mV and −90 mV at rest, with the intracellular cytoplasm electrically negative relative to the extracellular fluid [@purves2001neuroscience; @kandel2021principles]. This potential difference emerges from two coupled biological mechanisms: asymmetric **ion concentration gradients** built by ATP-driven membrane transporters and **selective membrane permeability** regulated by specialized transmembrane **ion channels** [@alberts2002mboc; @hille2001ionchannels].

## 3. Learning Objectives
1. Apply the standard physiological voltage sign convention $V_m = V_{\mathrm{in}} - V_{\mathrm{out}}$.
2. Distinguish chemical concentration gradients from electrostatic potential differences and define electrochemical gradients.
3. Compute idealized single-ion Nernst equilibrium potentials and multi-ion monovalent Goldman-Hodgkin-Katz (GHK) steady-state potentials using exact SI 2019 physical constants.
4. Explain why a living neuron's resting membrane potential is a metabolically maintained non-equilibrium steady state involving multiple permeant ions rather than a single-ion equilibrium.
5. Connect membrane capacitance to depolarization, hyperpolarization, and the tiny fractional ion movement required to generate physiological voltages.

## 4. Cellular Foundations
The hydrophobic core of a protein-free phospholipid bilayer is roughly 10^9 times less permeable to small hydrated inorganic ions (Na+, K+, Cl-, Ca2+) than to water [@alberts2002mboc]. Because this ~5 nm insulating barrier separates two conductive aqueous electrolyte solutions, it behaves electrically as a thin capacitor whose specific membrane capacitance is approximately 0.9 µF/cm² across multiple mammalian neuronal classes (commonly rounded to 1.0 µF/cm² in introductory calculations) [@gentet2000capacitance; @hille2001ionchannels]. Active transporters (`biology.cell.membrane-transport`), led by the **Na+/K+-ATPase** (exporting 3 Na+ and importing 2 K+ per ATP hydrolyzed), maintain high intracellular K+ and high extracellular Na+ [@clausen2017nakatpase; @purves2001neuroscience]. Passive **ion channels** contain narrow **selectivity filters** that force permeating ions to shed hydration water and flow rapidly down their electrochemical gradients [@alberts2002mboc; @hille2001ionchannels].

## 5. Biological Definitions
By standard neurophysiological convention, **membrane potential** is defined as $V_m = V_{\mathrm{in}} - V_{\mathrm{out}}$, with extracellular fluid referenced to 0 V [@purves2001neuroscience; @dayan2001theoretical]; a value of −70 mV therefore indicates that the cell interior is 70 mV negative relative to the exterior. A **concentration gradient** drives passive chemical **diffusion** from higher to lower concentration via thermal motion, whereas an **electrical potential difference** exerts an electrostatic force pulling cations toward negative regions and anions toward positive regions; their combination is the **electrochemical gradient** [@alberts2002mboc; @bear2016exploring].

An ion's **equilibrium potential** ($E_{\mathrm{ion}}$) is the unique transmembrane voltage at which electrostatic and diffusional forces on that single ion species cancel, giving zero net transmembrane flux [@nernst1889elektromotorische; @purves2001neuroscience]. The **resting membrane potential** ($V_{\mathrm{rest}}$) is the relatively stable baseline $V_m$ of an unstimulated neuron, typically negative because resting plasma membranes express abundant open **K+ leak channels** alongside smaller permeabilities to Na+ and Cl- [@alberts2002mboc; @kandel2021principles]. Under $V_m = V_{\mathrm{in}} - V_{\mathrm{out}}$, **depolarization** denotes a shift of $V_m$ to a less negative / more positive value ($\Delta V_m > 0$, such as −70 mV to −55 mV), whereas **hyperpolarization** denotes a shift to a more negative value ($\Delta V_m < 0$, such as −70 mV to −80 mV) [@bear2016exploring; @dayan2001theoretical].

## 6. Relevant Mechanisms
If a resting plasma membrane were permeable solely to K+, K+ ions would diffuse outward down their concentration gradient until the negative interior reached $E_{\mathrm{K}}$ (approximately −89.06 mV in a hypothetical mammalian-like classroom scenario). Living neuronal membranes, however, remain simultaneously permeable to multiple ions—primarily K+, a smaller resting Na+ leak, and Cl- [@hodgkin1949katz; @purves2001neuroscience]. Because $V_{\mathrm{rest}}$ settles between $E_{\mathrm{K}}$ and $E_{\mathrm{Na}}$, **neither K+ nor Na+ sits at thermodynamic equilibrium**: K+ experiences a continuous outward driving force ($V_m - E_{\mathrm{K}} > 0$) and Na+ experiences a continuous inward driving force ($V_m - E_{\mathrm{Na}} < 0$). Consequently, $V_{\mathrm{rest}}$ is a **non-equilibrium steady state** whose concentration gradients would gradually dissipate unless the ATP-consuming Na+/K+-ATPase continually pumped Na+ out and K+ back in [@clausen2017nakatpase; @attwell2001energy].

## 7. Mathematical Descriptions
Using exact SI 2019 defining constants ($R = N_A k_B = 8.314462618...\ \text{J mol}^{-1}\text{K}^{-1}$ and $F = N_A e = 96485.33212...\ \text{C mol}^{-1}$) [@bipm2019si]:
- **Single-Ion Nernst Equilibrium Potential:**
$$E_{\mathrm{ion}} = \frac{RT}{zF}\ln\left(\frac{[\mathrm{ion}]_{\mathrm{out}}}{[\mathrm{ion}]_{\mathrm{in}}}\right)$$
- **Monovalent Goldman-Hodgkin-Katz (GHK) Steady-State Voltage:**
$$V_m = \frac{RT}{F}\ln\left(\frac{P_{\mathrm{K}}[\mathrm{K}^+]_{\mathrm{out}} + P_{\mathrm{Na}}[\mathrm{Na}^+]_{\mathrm{out}} + P_{\mathrm{Cl}}[\mathrm{Cl}^-]_{\mathrm{in}}}{P_{\mathrm{K}}[\mathrm{K}^+]_{\mathrm{in}} + P_{\mathrm{Na}}[\mathrm{Na}^+]_{\mathrm{in}} + P_{\mathrm{Cl}}[\mathrm{Cl}^-]_{\mathrm{out}}}\right)$$
For the monovalent anion Cl- ($z = -1$), intracellular concentration enters the numerator and extracellular concentration enters the denominator [@goldman1943potential; @hodgkin1949katz].
- **Membrane Capacitance and Electrochemical Driving Force:**
$$Q = C_m V_m, \qquad I_C = C_m \frac{dV_m}{dt}, \qquad V_{\mathrm{df}} = V_m - E_{\mathrm{ion}}$$

## 8. Scientific Models
The **Nernst model** specifies ideal single-ion thermodynamic equilibrium [@nernst1889elektromotorische]. The **GHK constant-field model** generalizes equilibrium to a multi-ion zero-net-current steady state weighted by relative membrane permeabilities [@goldman1943potential; @hodgkin1949katz]. The **capacitive membrane model** links net ionic current to the rate of voltage change and reveals why generating −70 mV requires separating only an infinitesimal fraction (~0.0016% in an idealized 10 µm-radius spherical cell) of bulk intracellular K+ ions [@hille2001ionchannels; @dayan2001theoretical].

## 9. Worked Examples (Hypothetical Educational Concentrations)
At 37 °C (310.15 K), the thermal voltage $RT/F$ equals 26.726659 mV (at 25 °C / 298.15 K, the base-10 Nernst slope $(RT/F)\ln 10$ is 59.159350 mV/decade) [@bipm2019si]. Applying the Nernst equation to hypothetical classroom concentrations at 310.15 K yields:
- K+ (5 mM out / 140 mM in, $z=+1$): $E_{\mathrm{K}} = 26.726659 \ln(5/140) = -89.058694$ mV.
- Na+ (145 mM out / 12 mM in, $z=+1$): $E_{\mathrm{Na}} = 26.726659 \ln(145/12) = +66.598213$ mV.
- Cl- (110 mM out / 10 mM in, $z=-1$): $E_{\mathrm{Cl}} = -26.726659 \ln(110/10) = -64.087730$ mV.
- Ca2+ (2.0 mM out / 0.0001 mM in, $z=+2$): $E_{\mathrm{Ca}} = (26.726659/2)\ln(20000) = +132.343568$ mV.

For the same hypothetical monovalent concentrations with relative permeabilities $P_{\mathrm{K}}:P_{\mathrm{Na}}:P_{\mathrm{Cl}} = 1.0:0.04:0.45$, the GHK numerator is $1(5) + 0.04(145) + 0.45(10) = 15.30$ and the denominator is $1(140) + 0.04(12) + 0.45(110) = 189.98$, producing $V_m = 26.726659 \ln(15.30/189.98) = -67.326218$ mV—less negative than $E_{\mathrm{K}}$ (−89.06 mV) because of resting Na+ and Cl- permeability.

## 10. Biological Assumptions
Nernst and GHK derivations assume ideal dilute aqueous compartments (activity coefficients equal to 1), isothermal equilibrium or steady state, and spatially homogeneous bulk concentrations. GHK further assumes a constant transmembrane electric field, independent passive monovalent electrodiffusion, zero net passive ionic current, and omits direct electrogenic pump current (which hyperpolarizes living neurons by a few millivolts) [@goldman1943potential; @hille2001ionchannels].

## 11. Scientific Evidence
Walther Nernst derived the thermodynamic ionic equilibrium relation in 1889 [@nernst1889elektromotorische]. David Goldman formulated the constant-field equation in 1943 [@goldman1943potential], and Hodgkin and Katz demonstrated quantitative agreement with resting and action potentials in *Loligo* squid giant axons across external Na+ and K+ manipulations [@hodgkin1949katz]. Direct patch-clamp studies in rat pyramidal neurons and glia measured specific membrane capacitance near 0.9 µF/cm² across multiple cell classes [@gentet2000capacitance].

## 12. Common Misconceptions
First, the resting membrane potential does not generally equal $E_{\mathrm{K}}$, because nonzero resting permeability to Na+ (and Cl-) shifts $V_{\mathrm{rest}}$ positive to $E_{\mathrm{K}}$ [@purves2001neuroscience]. Second, establishing −70 mV does not substantially alter bulk intracellular K+ concentration: only ~0.0016% of cytosolic K+ in an idealized 10 µm-radius cell shifts to the membrane interface, preserving bulk electroneutrality [@hille2001ionchannels]. Third, the Na+/K+-ATPase does not directly generate most of the −70 mV potential through electrogenic current; rather, its primary role is maintaining the concentration gradients that passive selective channels translate into voltage [@kandel2021principles; @clausen2017nakatpase].

## 13. Model Limitations
Living membranes exhibit non-ideal ionic activities, saturable single-file permeation inside narrow selectivity filters, voltage- and ligand-gated permeability shifts, divalent Ca2+ fluxes, direct electrogenic pump contributions, and spatially non-uniform membrane potentials across complex dendritic trees [@alberts2002mboc; @hille2001ionchannels].

## 14. Relationships to Other Scientific Disciplines
Membrane potential links **Biology** (`biology.cell.membrane-transport`) with **Chemistry** (chemical potential, ionic valence, hydration shells, electrolyte thermodynamics), **Physics** (electrostatics, parallel-plate capacitance $Q=C_m V_m$, Fickian diffusion), and **Mathematics** (natural logarithms, scaling invariants) [@alberts2002mboc; @dayan2001theoretical; @gerstner2014neuronal].

## 15. Inline Scientific Citation Keys
`kandel2021principles`, `purves2001neuroscience`, `augustine2023neuroscience`, `bear2016exploring`, `alberts2002mboc`, `alberts2022mboc7`, `hille2001ionchannels`, `dayan2001theoretical`, `gerstner2014neuronal`, `mitocw901`, `bipm2019si`, `attwell2001energy`, `nernst1889elektromotorische`, `goldman1943potential`, `hodgkin1949katz`, `clausen2017nakatpase`, `gentet2000capacitance`.

## 16. Summary
Membrane potential ($V_m = V_{\mathrm{in}} - V_{\mathrm{out}}$) reflects a nanoscale charge separation across the capacitive phospholipid bilayer produced by selective ion permeabilities acting on actively maintained concentration gradients. Single-ion Nernst potentials define electrochemical reference points, while living resting potentials are multi-ion non-equilibrium steady states approximated by the Goldman-Hodgkin-Katz equation and sustained metabolically by the Na+/K+-ATPase.
