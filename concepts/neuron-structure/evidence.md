# Scientific Evidence and Provenance Record: Neuron Structure

- **Concept ID:** `neuroscience.fundamentals.neuron-structure` | **Version:** `0.1.0`
- **Validation Level:** `L0` | **License:** `NOASSERTION` | **Access / Review Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance
Authoritative neuroscience and cell-biology textbooks (`kandel2021principles`, `purves2001neuroscience`, `augustine2023neuroscience`, `bear2016exploring`, `alberts2002mboc`, `alberts2022mboc7`), public academic resources (`ninds2025neuron`, `sfn2018brainfacts`, `mitocw901`), and peer-reviewed reviews and primary modeling studies (`leterrier2018ais`, `kapitein2015microtubule`, `rasband2021nodes`, `allen2018glia`, `zeng2017celltypes`, `attwell2001energy`, `harris2012synapticenergy`, `beniaguev2021single`, `stuart2015dendritic`) were verified against publisher records, academic library catalogs, NCBI Bookshelf, PubMed, and PubMed Central (accessed 2026-12-17). All explanations are original; no copyrighted text or figures are reproduced.

## 2. Major Claim-to-Source Mappings
| Scientific Claim | Source Key & Verified Location | Biological Context | Assumptions & Limitations |
| :--- | :--- | :--- | :--- |
| Neurons are discrete eukaryotic cells with soma, nucleus (~5–10 µm), rough ER, Golgi, mitochondria, dendrites (up to ~100,000 inputs), and axons. | `bear2016exploring` (Ch. 2, pp. 24–52); `purves2001neuroscience` (Ch. 1, NBK11103); `kandel2021principles` (Ch. 7); `alberts2002mboc` (Ch. 11 NBK26910, Ch. 16 NBK21051) | Mammalian and vertebrate central/peripheral neurons | Soma diameters and dendritic spine densities vary widely across cell classes and taxa. |
| AIS anchors ~30-fold enriched Na+ channels via ankyrin-G and ~190 nm periodic actin/spectrin rings, acting as spike trigger and polarity diffusion barrier. | `leterrier2018ais` (pp. 2135–2145, PMC6596274) | Cultured rodent hippocampal and mammalian central neurons | AIS length, position, and channel subunit composition vary by cell type and developmental stage. |
| Axonal microtubules are uniformly plus-end-out while mammalian dendrites show mixed polarity, guiding directional kinesin/dynein transport. | `kapitein2015microtubule` (pp. 492–506) | Vertebrate neurons (contrasted with invertebrate polarity patterns) | Invertebrate dendritic polarity differs from mammalian mixed polarity. |
| Nodes of Ranvier assemble between myelinated internodes formed by CNS oligodendrocytes or PNS Schwann cells via ankyrins, spectrins, and adhesion molecules. | `rasband2021nodes` (pp. 7–20); `allen2018glia` (pp. 181–185, PMC6292669) | Myelinated vertebrate CNS and PNS axons | Does not generalize to unmyelinated fibers. |
| Glia actively regulate cell number, synaptogenesis, ion/transmitter buffering, myelination, and circuit refinement. | `allen2018glia` (PMC6292669); `ninds2025neuron` | Mammalian and model-organism CNS/PNS | Molecular glial markers (e.g., GFAP) are not universal across all bilaterian taxa. |
| Neuronal diversity spans morphological, physiological, and transcriptomic axes across dozens to hundreds of cell types. | `zeng2017celltypes` (pp. 530–546); `ninds2025neuron` | Mammalian retina and cerebral cortex | Consensus operational boundaries between discrete cell types remain under investigation. |
| Grey-matter energy budgets assume ~25% housekeeping vs. ~75% signaling ATP use, with synaptic transmission dominating brain energy expenditure. | `attwell2001energy` (pp. 1133–1145); `harris2012synapticenergy` (pp. 762–777) | Rodent cerebral cortex grey-matter biophysical modeling estimates | Housekeeping sub-process allocations carry high experimental uncertainty. |
| Active cortical pyramidal dendrites perform nonlinear computations exceeding single artificial point neurons. | `stuart2015dendritic` (pp. 1713–1721); `beniaguev2021single` (pp. 2727–2739.e3) | Biophysical compartmental model of cortical pyramidal neuron plus slice/in vivo dendritic studies | Deep-ANN correspondence is a modeling finding for one cortical cell class, not a literal circuit identity. |

## 3. Verification Methods, Assumptions, and Execution Status
- **Conceptual & Mathematical Verification:** Taxonomy boundaries (`anaxonic`, `pseudounipolar`, `bipolar`, `multipolar`), compartment-rank monotonicity, CNS/PNS glial matching, and synthetic graph in-/out-degrees were independently verified by direct enumeration and textbook cross-checking.
- **Computational Verification Status:** `examples.py` passed `ast.parse`/`compile` and **11/11** cases in `test_cases.json` in a Python 3 research sandbox (deterministic, standard library only, exact equality `abs_tol=0.0`). Post-packaging repository CI remains **NOT RUN**.
- **Model Assumptions & Numerical Limitations:** Discrete taxonomy rules assume 0 or 1 canonical axon and <=20 nodes per synthetic compartment diagram; no continuous geometry, transport kinetics, or floating-point biophysics are modeled.
- **Synthetic vs. Biological Distinction:** `examples.py` operates strictly on abstract labels and a 5-node toy compartment graph; passing tests verifies code consistency only and constitutes zero biological or clinical evidence.

## 4. Biological Variability, Generalization Limits, and Open Questions
Neuronal morphology varies drastically across species, developmental windows, and brain regions, limiting generalization from multipolar cortical or spinal prototypes to invertebrate or anaxonic neurons. Unresolved questions include multi-modal consensus criteria for defining neuronal cell types (`zeng2017celltypes`), precise partitioning of housekeeping ATP expenditure (`harris2012synapticenergy`), and the computational scope of neuron-glia interactions (`allen2018glia`).

## 5. Governance and Disclosures
- **AI-Generated Research Disclosure:** Drafted via AI-assisted scientific synthesis under AZWORXSCIENCE Mission 08 instructions.
- **Pending Reviews:** Independent human neurobiology peer review and formal third-party rights/licensing clearance remain deferred.
- **Governance Status:** Validation level `L0`; license `NOASSERTION`; strictly nonclinical educational scope.
