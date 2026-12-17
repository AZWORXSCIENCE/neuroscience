# Scientific Evidence and Provenance Record: Membrane Potential

- **Concept ID:** `neuroscience.fundamentals.membrane-potential` | **Version:** `0.1.0`
- **Validation Level:** `L0` | **License:** `NOASSERTION` | **Access / Review Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance
Primary electrochemistry and electrophysiology publications (`nernst1889elektromotorische`, `goldman1943potential`, `hodgkin1949katz`, `gentet2000capacitance`), metrology standards (`bipm2019si`), peer-reviewed reviews (`clausen2017nakatpase`, `attwell2001energy`), and canonical textbooks (`kandel2021principles`, `purves2001neuroscience`, `augustine2023neuroscience`, `bear2016exploring`, `alberts2002mboc`, `alberts2022mboc7`, `hille2001ionchannels`, `dayan2001theoretical`, `gerstner2014neuronal`, `mitocw901`) were verified via PMC, PubMed, NCBI Bookshelf, BIPM, and publisher/library records (accessed 2026-12-17).

## 2. Major Claim-to-Source Mappings
| Scientific Claim | Source Key & Verified Location | Biological Context | Assumptions & Limitations |
| :--- | :--- | :--- | :--- |
| Resting neuronal membrane potentials typically lie between −40 mV and −90 mV ($V_{\mathrm{in}} - V_{\mathrm{out}}$). | `purves2001neuroscience` (Ch. 2, NBK11069); `kandel2021principles` (Ch. 9) | Diverse invertebrate and mammalian neurons | Varies substantially across neuron types, temperature, and extracellular K+. |
| Protein-free lipid bilayers are ~10^9 times less permeable to Na+/K+ than water; K+ leak channels dominate resting permeability. | `alberts2002mboc` (Ch. 11, NBK26815, NBK26910) | Synthetic lipid bilayers and animal plasma membranes | Biological membranes contain dense channel and transporter mixtures. |
| Single-ion electrochemical equilibrium obeys the Nernst equation. | `nernst1889elektromotorische` (pp. 129–181); `hille2001ionchannels` (3rd ed.) | Ideal dilute ionic solutions across selective membranes | Approximates thermodynamic activities by concentrations; assumes single-ion equilibrium. |
| Multi-ion steady-state potentials follow the monovalent GHK equation, matching squid giant axon experiments. | `goldman1943potential` (pp. 37–60, PMC2142582); `hodgkin1949katz` (pp. 37–77, PMC1392331) | *Loligo* squid giant axon and homogeneous membrane models | Constant-field assumption; omits divalent ions and electrogenic pump current. |
| Specific membrane capacitance is approximately 0.9 µF/cm² across multiple mammalian neuronal classes. | `gentet2000capacitance` (pp. 314–320, PMC1300935) | Patch-clamp measurements in Wistar rat pyramidal neurons and glia | Effective whole-cell measurements are complicated by extensive non-isopotential dendritic arbors. |
| Na+/K+-ATPase isoforms actively maintain transmembrane Na+/K+ gradients at substantial ATP cost. | `clausen2017nakatpase` (PMC5459889); `attwell2001energy` (pp. 1133–1145) | Mammalian excitable tissues and cortical grey matter | Electrogenic stoichiometry (3 Na+ : 2 K+) also imparts a small hyperpolarizing offset omitted from basic GHK. |
| Exact SI 2019 defining constants fix $R = N_A k_B$ and $F = N_A e$ without measurement uncertainty. | `bipm2019si` (9th ed., DOI `10.59161/AUEZ1291`) | International metrology standard | Exact physical constants do not reduce biological concentration variability. |

## 3. Verification Methods, Assumptions, and Execution Status
- **Mathematical & Analytical Verification:** Independent symbolic derivation of Nernst and GHK equations, exact SI 2019 constants, dimensional cancellation, single-ion reduction ($P_{\mathrm{Na}}=P_{\mathrm{Cl}}=0 \implies V_m=E_{\mathrm{K}}$), permeability scale invariance, and anion sign inversion ($z=-1$).
- **Computational Verification Status:** `examples.py` passed `ast.parse`/`compile` and **12/12** cases in `test_cases.json` in a Python 3 research sandbox (`abs_tol=1e-9` for logarithmic outputs, `1e-12` for exact rational operations, deterministic). Final packaged repository CI remains **NOT RUN**.
- **Model Assumptions & Numerical Limitations:** Assumes ideal dilute solutions, constant transmembrane electric field, monovalent passive diffusion only, and IEEE-754 double-precision floating-point arithmetic.
- **Synthetic vs. Biological Distinction:** All concentrations (e.g., 5/140 mM K+, 145/12 mM Na+) are hypothetical educational values rather than clinical measurements or experimental recordings from real individuals.

## 4. Biological Variability, Generalization Limits, and Open Questions
Resting potentials vary across cell compartments, species (e.g., marine squid axons versus mammalian CNS neurons), developmental states (especially intracellular Cl- regulation), and metabolic conditions. Open biophysical questions include nanoscale electrostatic screening inside channel vestibules and transient microdomain ion depletion inside tiny dendritic spines.

## 5. Governance and Disclosures
AI-generated nonclinical educational draft; strictly excludes clinical assessment, human experimentation, or electrical stimulation procedures; independent human neuroscientist review and formal rights clearance remain deferred; validation level `L0`; license `NOASSERTION`.
