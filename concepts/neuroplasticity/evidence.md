# Scientific Evidence and Provenance Record: Neuroplasticity

- **Concept ID:** `neuroscience.fundamentals.neuroplasticity` | **Version:** `0.1.0`
- **Validation Level:** `L0` | **License:** `NOASSERTION` | **Access / Review Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance
Seminal theoretical and experimental publications (`hebb1949organization`, `bliss1973ltp`, `oja1982simplified`, `dudek1992ltd`), major reviews (`hensch2005critical`, `citri2008synaptic`, `holtmaat2009structural`, `turrigiano2012homeostatic`, `zador2019critique`), competing primary human neurogenesis studies and consensus review (`sorrells2018neurogenesis`, `boldrini2018neurogenesis`, `kempermann2018neurogenesis`), and canonical textbooks (`kandel2021principles`, `purves2001neuroscience`, `augustine2023neuroscience`, `bear2016exploring`, `dayan2001theoretical`, `gerstner2014neuronal`, `ninds2025neuron`, `sfn2018brainfacts`) were verified via PMC, PubMed, NCBI Bookshelf, and publisher records (accessed 2026-12-17).

## 2. Major Claim-to-Source Mappings
| Scientific Claim | Source Key & Verified Location | Biological Context | Assumptions & Limitations |
| :--- | :--- | :--- | :--- |
| Hebb postulated co-activation-dependent synaptic strengthening underlying cell assemblies. | `hebb1949organization` (p. 62) | Theoretical neuropsychological postulate | Lacked explicit weakening and homeostatic normalization rules required for circuit stability. |
| Long-term potentiation (LTP) persists for hours in mammalian hippocampal pathways with notable response variability. | `bliss1973ltp` (pp. 331–356, PMC1350458) | Perforant path to dentate gyrus in urethane-anaesthetized rabbits (15/18 animals; 30 min–10 hr; all 3 parameters potentiated in 29%) | Experimental pathway activation differs from natural awake firing; individual response metrics varied markedly. |
| Homosynaptic NMDA-receptor-dependent LTD weakens hippocampal CA1 synapses. | `dudek1992ltd` (pp. 4363–4367, PMC49082) | Rat hippocampal area CA1 slices | Generalization across age, brain region, and freely moving adult animals varies substantially. |
| Homeostatic synaptic scaling stabilizes firing around a set point proportionally across synapses while preserving relative differences. | `turrigiano2012homeostatic` (a005736, PMC3249629) | Mammalian cortical/hippocampal cultures and in vivo sensory deprivation studies | Scaling rules differ across excitatory and inhibitory synapse classes. |
| Oja's rule stabilizes Hebbian weight growth toward unit Euclidean norm and extracts the first principal component. | `oja1982simplified` (pp. 267–273) | Linear mathematical neuron abstraction | First-order small learning-rate approximation; omits spike timing and molecular signaling. |
| Multiple forms of short/long-term synaptic, structural spine, and developmental critical-period plasticity shape neural circuits. | `citri2008synaptic` (pp. 18–41); `holtmaat2009structural` (pp. 647–658); `hensch2005critical` (pp. 877–888) | Mammalian hippocampus and cerebral cortex | Mechanisms and plasticity windows vary sharply across cortical areas and developmental stages. |
| Adult human hippocampal neurogenesis remains scientifically contested across histological studies. | `sorrells2018neurogenesis` (Nature 555:377–381, PMC6179355); `boldrini2018neurogenesis` (Cell Stem Cell 22:589–599.e5, PMC5957089); `kempermann2018neurogenesis` (PMC6035081) | Post-mortem and surgical human hippocampal dentate gyrus specimens | Highly sensitive to fixation protocols, post-mortem delay, pathology history, and marker specificity. |

## 3. Verification Methods, Assumptions, and Execution Status
- **Mathematical & Analytical Verification:** Exponential divergence proof for naive Hebb, boundedness proof for clipped leaky Hebb, first-order Taylor derivation and unit-norm fixed point of Oja's rule, and exact ratio-preservation proof for multiplicative homeostatic scaling.
- **Computational Verification Status:** `examples.py` passed `ast.parse`/`compile` and **12/12** cases in `test_cases.json` in a Python 3 research sandbox (`abs_tol=1e-12`, deterministic). Packaged repository CI remains **NOT RUN**.
- **Model Assumptions & Numerical Limitations:** Assumes dimensionless scalar weights and rates, bounded learning rate $\eta \in [0, 0.5]$ for Oja stability, strictly positive observed/target rates for scaling, and IEEE-754 double precision.
- **Synthetic vs. Biological Distinction:** All weight vectors and firing rates are synthetic educational values; no biological measurements, experimental induction parameters, or brain-training claims are made.

## 4. Biological Variability, Generalization Limits, and Open Questions
Plasticity expression depends strongly on species, developmental age, neuromodulatory state, and prior synaptic history. Major open questions include how molecular synaptic remodeling maps causally onto complex memory storage, how biological networks solve multi-layer credit assignment (`zador2019critique`), and the true magnitude and functional role of adult human hippocampal neurogenesis (`kempermann2018neurogenesis`).

## 5. Governance and Disclosures
AI-generated nonclinical educational draft; strictly excludes brain-training programs, medical recommendations, neurochemical interventions, brain stimulation instructions, and human/animal experimentation protocols; independent human review and rights clearance deferred; validation level `L0`; license `NOASSERTION`.
