# Scientific Evidence and Provenance Record: Biological Neural Networks

- **Concept ID:** `neuroscience.fundamentals.neural-networks` | **Version:** `0.1.0`
- **Validation Level:** `L0` | **License:** `NOASSERTION` | **Access / Review Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance
Foundational mathematical modeling (`mcculloch1943logical`), major systems-neuroscience reviews (`luo2021architectures`, `bullmore2009complex`, `zador2019critique`, `vaaga2014dual`, `beniaguev2021single`), and core textbooks (`kandel2021principles`, `purves2001neuroscience`, `dayan2001theoretical`, `gerstner2014neuronal`) were verified via PMC, PubMed, Springer DOI, and publisher records (accessed 2026-12-17).

## 2. Major Claim-to-Source Mappings
| Scientific Claim | Source Key & Verified Location | Biological Context | Assumptions & Limitations |
| :--- | :--- | :--- | :--- |
| Biological circuits are built from recurring motifs (feedforward, feedback/recurrent, convergent, divergent, lateral inhibition). | `luo2021architectures` (Science 373:eabg7285, PMC8916593); `kandel2021principles` (Ch. 3, 5) | Comparative invertebrate and vertebrate nervous systems | Real circuits combine motifs with extensive cell-type diversity and neuromodulation. |
| Brain structural and functional connectivity can be analyzed with graph metrics (nodes, adjacency matrices, degrees, hubs, modularity). | `bullmore2009complex` (pp. 186–198) | Macroscale neuroimaging (MRI/DTI/EEG/MEG) and mesoscale connectomics | Thresholding continuous association matrices to binary graphs discards weight and directional nuance. |
| Binary threshold-unit networks formalize elementary discrete-time network logic. | `mcculloch1943logical` (pp. 115–133); `dayan2001theoretical` (Ch. 7) | Idealized mathematical threshold units | Omits spike timing, analog dendritic nonlinearities, and continuous conductance dynamics. |
| Animal brains differ fundamentally from standard ANNs via genetically compressed innate wiring ("genomic bottleneck") and complex single-cell computation. | `zador2019critique` (PMC6704116); `beniaguev2021single` (pp. 2727–2739.e3) | Comparative theoretical neuroscience and cortical pyramidal compartmental modeling | Conceptual and modeling synthesis; biological credit assignment remains an open problem. |

## 3. Verification Methods, Assumptions, and Execution Status
- **Mathematical & Analytical Verification:** Matrix-vector products under explicit $W_{ij}: j \to i$ convention, DFS cycle detection, degree sums, feedforward propagation, coincidence detection, E/I cancellation, and period-2 oscillation verified by hand.
- **Computational Verification Status:** `examples.py` passed `ast.parse`/`compile` and **11/11** cases in `test_cases.json` in a Python 3 research sandbox (deterministic, bounded $N \le 20$, steps $\le 1000$). Packaged repository CI remains **NOT RUN**.
- **Model Assumptions & Numerical Limitations:** Binary states $\{0, 1\}$, synchronous discrete clock steps, static signed dimensionless weights, finite state space $2^N$.
- **Synthetic vs. Biological Distinction:** All graphs are 2-to-3-node synthetic educational toys; zero real human/animal connectome data or personal data are used, and zero cognitive, clinical, or consciousness claims are made.

## 4. Biological Variability, Generalization Limits, and Open Questions
Living circuits are dynamically reconfigured by neuromodulators and glia, operate asynchronously in continuous time, and span billions of heterogeneous cells. Open questions include how anatomical connectomes constrain emergent population dynamics and how observed neural activity maps onto behavioral or cognitive states (`bullmore2009complex`, `luo2021architectures`).

## 5. Governance and Disclosures
AI-generated nonclinical educational draft; strictly excludes personal data collection, behavioral prediction, or clinical modeling; independent human scientific review and formal rights clearance deferred; validation level `L0`; license `NOASSERTION`.
