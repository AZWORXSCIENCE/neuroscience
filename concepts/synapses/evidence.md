# Scientific Evidence and Provenance Record: Synapses

- **Concept ID:** `neuroscience.fundamentals.synapses` | **Version:** `0.1.0`
- **Validation Level:** `L0` | **License:** `NOASSERTION` | **Access / Review Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance
Landmark experimental electrophysiology (`delcastillo1954quantal`), peer-reviewed mechanistic reviews (`sudhof2013release`, `pereda2014electrical`, `benari2002gaba`, `vaaga2014dual`, `magee2000dendritic`, `stuart2015dendritic`, `harris2012synapticenergy`), and core neuroscience textbooks (`kandel2021principles`, `purves2001neuroscience`, `augustine2023neuroscience`, `bear2016exploring`, `dayan2001theoretical`, `gerstner2014neuronal`, `sfn2018brainfacts`) were verified via PMC, PubMed, NCBI Bookshelf, and publisher records (accessed 2026-12-17).

## 2. Major Claim-to-Source Mappings
| Scientific Claim | Source Key & Verified Location | Biological Context | Assumptions & Limitations |
| :--- | :--- | :--- | :--- |
| Chemical transmission operates in discrete vesicular quanta with probabilistic release. | `delcastillo1954quantal` (pp. 560–573, PMC1366292) | Frog neuromuscular junction under low-Ca2+/high-Mg2+ conditions | Central synapses typically possess far fewer release sites than neuromuscular junctions, increasing failure probability. |
| Active-zone Ca2+ influx activates synaptotagmin-1 and SNARE zippering to trigger sub-millisecond synaptic vesicle fusion. | `sudhof2013release` (pp. 675–690, PMC3866025) | Mammalian central chemical synapses and molecular fusion complexes | Exact sub-millisecond conformational intermediates of SNARE-synaptotagmin-complexin remain actively researched. |
| Electrical synapses (gap junctions built from connexons/connexins such as Cx36) mediate rapid ionic and metabolite coupling and interact with chemical synapses. | `pereda2014electrical` (pp. 250–263, PMC4091911); `purves2001neuroscience` (Ch. 5, NBK11164) | Vertebrate and invertebrate CNS (e.g., mammalian thalamic reticular nucleus) | Electrical-synapse density varies across brain regions and developmental stages. |
| GABA exerts depolarizing/excitatory actions during early development depending on intracellular Cl- gradients. | `benari2002gaba` (pp. 728–739) | Developing mammalian hippocampus and neocortex | Developmental reversal shift depends on maturation of Cl- transport homeostasis. |
| Dual-transmitter neurons co-release and co-transmit multiple neurotransmitters, regulated across development and after perturbation. | `vaaga2014dual` (pp. 25–32, PMC4231002) | Mammalian central neural circuits | Refutes overly rigid "one neuron, one fixed transmitter effect" simplifications. |
| Dendritic integration spans passive cable attenuation, sublinear shunting, and active nonlinear dendritic spikes. | `magee2000dendritic` (pp. 181–190); `stuart2015dendritic` (pp. 1713–1721) | Mammalian hippocampal/cortical pyramidal, Purkinje, and retinal neurons | Active dendritic conductances differ substantially across cell types. |
| Most brain energy expenditure supports synaptic transmission. | `harris2012synapticenergy` (pp. 762–777) | Mammalian grey-matter bioenergetic synthesis | Presynaptic vs. postsynaptic energy shares vary with firing rate and synapse morphology. |

## 3. Verification Methods, Assumptions, and Execution Status
- **Mathematical & Analytical Verification:** Exact hand-verified inner products, opposite-weight cancellation, finite geometric series closed form for discrete leaky decay, ohmic synaptic current signs, and uniform binomial expectation $m = N p_r$.
- **Computational Verification Status:** `examples.py` passed `ast.parse`/`compile` and **11/11** cases in `test_cases.json` in a Python 3 research sandbox (`abs_tol=1e-12`, deterministic). Final packaged repository CI remains **NOT RUN**.
- **Model Assumptions & Numerical Limitations:** Assumes dimensionless scalar weights, passive leak factor $0 \le \lambda < 1$, sequence lengths $\le 1000$, and IEEE-754 double precision; omits conductance shunting dynamics and stochastic release sampling.
- **Synthetic vs. Biological Distinction:** Dimensionless weights (`[0.8, 0.5, -0.6]`) and pulse sequences are synthetic classroom abstractions, never measured biological conductances or pharmacological responses.

## 4. Biological Variability, Generalization Limits, and Open Questions
Release probability, vesicle-pool size, receptor subunit expression, and astrocytic uptake vary markedly across synapse classes. Open scientific questions include exact atomic-scale SNARE-synaptotagmin fusion mechanics (`sudhof2013release`) and how clustered active dendritic integration operates during natural awake behavior (`stuart2015dendritic`).

## 5. Governance and Disclosures
AI-generated nonclinical educational draft; strictly excludes drug-selection instructions, receptor-targeting interventions, chemical manipulation procedures, and experimental stimulation methods; independent human review and rights clearance deferred; validation level `L0`; license `NOASSERTION`.
