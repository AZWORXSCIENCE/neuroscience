# Scientific Evidence and Provenance Record: Neural Signaling

- **Concept ID:** `neuroscience.fundamentals.neural-signaling` | **Version:** `0.1.0`
- **Validation Level:** `L0` | **License:** `NOASSERTION` | **Access / Review Date:** `2026-12-17`

## 1. Research Methodology and Source Provenance
Landmark experimental physiology (`adrian1926impulses`, `huxley1949saltatory`, `hodgkin1949katz`, `hodgkin1952quantitative`), historical and contemporary reviews (`abbott1999lapicque`, `bean2007action`, `faisal2008noise`, `leterrier2018ais`, `rasband2021nodes`), and foundational textbooks (`kandel2021principles`, `purves2001neuroscience`, `augustine2023neuroscience`, `bear2016exploring`, `alberts2002mboc`, `hille2001ionchannels`, `dayan2001theoretical`, `gerstner2014neuronal`, `mitocw901`) were verified via PMC, PubMed, NCBI Bookshelf, EPFL online book, and publisher catalogs (accessed 2026-12-17).

## 2. Major Claim-to-Source Mappings
| Scientific Claim | Source Key & Verified Location | Biological Context | Assumptions & Limitations |
| :--- | :--- | :--- | :--- |
| Action potentials arise from voltage-dependent Na+ activation/inactivation and delayed K+ activation, propagating actively (18.8 m/s calculated). | `hodgkin1952quantitative` (pp. 500–544, PMC1392413); `purves2001neuroscience` (Ch. 3, NBK11003) | *Loligo* squid giant axon voltage-clamp and space-clamped experiments | Squid giant axon relies on two primary voltage-gated conductances, far simpler than mammalian central neurons. |
| Mammalian central neurons express >12 voltage-dependent ion channel classes with spikes initiated at the AIS (~30–50 µm from pyramidal soma; thresholds ~−55 to −40 mV). | `bean2007action` (pp. 451–465); `leterrier2018ais` (PMC6596274) | Mammalian brain-slice and dissociated central neurons | Firing threshold is dynamic during ongoing firing rather than a rigid constant. |
| Myelinated axons conduct impulses saltatorily across nodes of Ranvier, raising velocity and lowering ionic pumping cost. | `huxley1949saltatory` (pp. 315–339, PMC1392492); `rasband2021nodes` (pp. 7–20) | Isolated frog peripheral myelinated nerve fibers and vertebrate myelinated tracts | Conduction velocity depends on fiber diameter, myelin geometry, and internodal spacing. |
| Sensory stimulus strength modulates firing frequency rather than impulse amplitude in single end-organ fibers. | `adrian1926impulses` (pp. 151–171, PMC1514782); `dayan2001theoretical` (Ch. 1) | Single sensory nerve end-organ recordings | Temporal spike patterns (ISIs, bursts, latencies) carry additional information beyond mean firing rate. |
| Integrate-and-fire models abstract subthreshold RC integration and firing thresholds (Lapicque 1907) while omitting spike kinetics. | `abbott1999lapicque` (pp. 303–304); `gerstner2014neuronal` (Ch. 1, Sec. 1.3–1.4) | Idealized point-neuron modeling | Omits channel gating, spike waveforms, adaptation, shunting inhibition, and spatial dendrites. |
| Biological neural signaling exhibits ubiquitous noise across molecular, synaptic, and network scales. | `faisal2008noise` (pp. 292–303, PMC2631351) | Molecular to systems-level animal nervous systems | Deterministic classroom LIF models intentionally omit intrinsic stochasticity. |

## 3. Verification Methods, Assumptions, and Execution Status
- **Mathematical & Analytical Verification:** Hand-verified subthreshold geometric decay, threshold crossing/reset, absolute refractory silencing, monotonic firing-rate scaling with input drive, exact ISI/Hz arithmetic, and cable scaling ($\sqrt{64/4}=4.0$ m).
- **Computational Verification Status:** `examples.py` passed `ast.parse`/`compile`, **12/12** cases in `test_cases.json`, and an additional monotonic rate-coding invariant check in a Python 3 research sandbox (`abs_tol=1e-12`, deterministic). Packaged repository CI remains **NOT RUN**.
- **Model Assumptions & Numerical Limitations:** Assumes dimensionless state $v_t$, passive decay $\alpha \in [0, 1)$, fixed threshold, discrete absolute refractory steps, bounded sequence length $\le 2000$, and IEEE-754 double precision.
- **Synthetic vs. Biological Distinction:** All LIF inputs and cable parameters are synthetic dimensionless or idealized classroom numbers, never biological recordings or neural stimulation parameters.

## 4. Biological Variability, Generalization Limits, and Open Questions
Spike shapes, channel repertoires, and coding schemes vary strongly across cell classes and species, limiting generalization from unmyelinated squid axons or point-neuron models to intact mammalian cortex. Open questions include the relative roles of precise spike timing vs. rate codes and how neural noise interacts with reliable computation (`faisal2008noise`).

## 5. Governance and Disclosures
AI-generated nonclinical educational draft; strictly excludes real neural stimulation parameters, electrode placement, or biological experiments; independent human review and rights clearance deferred; validation level `L0`; license `NOASSERTION`.
