"""Educational computational models for Concept 03: Synapses.

Canonical ID: neuroscience.fundamentals.synapses
Version: 0.1.0
Scope: Dimensionless synthetic synaptic summation models, conceptual reversal-
potential classification, and elementary quantal mean calculation. Explicitly
distinct from directly measured biological synaptic conductances or clinical
pharmacology.
"""

from __future__ import annotations

import math
from collections.abc import Sequence


def _require_finite_number(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number (not bool).")
    val = float(value)
    if not math.isfinite(val):
        raise ValueError(f"{name} must be finite.")
    return val


def _require_non_bool_int(value: object, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer (not bool).")
    return value


def spatial_weighted_sum(
    weights: Sequence[float],
    inputs: Sequence[float],
) -> float:
    """Compute an abstract dimensionless spatial weighted sum S = sum(w_i * x_i).

    Positive synthetic weights illustrate excitatory contributions; negative
    synthetic weights illustrate inhibitory contributions. Computational weights
    are idealized dimensionless scalars, not biological conductance measurements.
    """
    if isinstance(weights, (str, bytes)) or not isinstance(weights, Sequence):
        raise TypeError("weights must be a sequence of finite real numbers.")
    if isinstance(inputs, (str, bytes)) or not isinstance(inputs, Sequence):
        raise TypeError("inputs must be a sequence of finite real numbers.")
    if len(weights) != len(inputs):
        raise ValueError("weights and inputs must have equal length.")
    if len(weights) > 1000:
        raise ValueError("Sequence length exceeds educational bound of 1000.")

    total = 0.0
    for idx, (w_raw, x_raw) in enumerate(zip(weights, inputs)):
        w = _require_finite_number(w_raw, f"weights[{idx}]")
        x = _require_finite_number(x_raw, f"inputs[{idx}]")
        total += w * x
    return total


def temporal_summation_trace(
    inputs: Sequence[float],
    decay_factor: float,
    initial_state: float = 0.0,
) -> list[float]:
    """Simulate discrete-time leaky temporal summation: u_t = lambda * u_{t-1} + I_t.

    Parameters
    ----------
    inputs : Sequence[float]
        Dimensionless synthetic synaptic input sequence [I_1, ..., I_T].
    decay_factor : float
        Dimensionless passive decay factor lambda in [0.0, 1.0).
        Corresponds to exp(-dt / tau_m) in a passive RC membrane abstraction.
    initial_state : float, default=0.0
        Dimensionless initial postsynaptic deflection u_0.

    Returns
    -------
    list[float]
        Sequence [u_1, ..., u_T] of dimensionless postsynaptic states.
    """
    if isinstance(inputs, (str, bytes)) or not isinstance(inputs, Sequence):
        raise TypeError("inputs must be a sequence of finite real numbers.")
    if len(inputs) > 1000:
        raise ValueError("Input sequence length exceeds educational bound of 1000.")

    lam = _require_finite_number(decay_factor, "decay_factor")
    if lam < 0.0 or lam >= 1.0:
        raise ValueError("decay_factor must satisfy 0.0 <= decay_factor < 1.0.")
    state = _require_finite_number(initial_state, "initial_state")

    trace: list[float] = []
    for idx, i_raw in enumerate(inputs):
        inp = _require_finite_number(i_raw, f"inputs[{idx}]")
        state = lam * state + inp
        trace.append(state)
    return trace


def classify_postsynaptic_effect(
    v_rest_mv: float,
    e_rev_mv: float,
    v_threshold_mv: float,
) -> str:
    """Classify idealized postsynaptic action from reversal potential context.

    Illustrates why neurotransmitter action depends on receptor ion selectivity
    and intracellular/extracellular gradients (E_rev) rather than being an
    intrinsic fixed property of the neurotransmitter molecule alone.
    """
    v_rest = _require_finite_number(v_rest_mv, "v_rest_mv")
    e_rev = _require_finite_number(e_rev_mv, "e_rev_mv")
    v_th = _require_finite_number(v_threshold_mv, "v_threshold_mv")

    if v_rest >= v_th:
        raise ValueError("v_rest_mv must be strictly less than v_threshold_mv.")
    if e_rev > v_th:
        return "excitatory_depolarizing"
    if e_rev < v_rest:
        return "inhibitory_hyperpolarizing"
    return "inhibitory_shunting_or_subthreshold"


def expected_quantal_content(
    release_sites: int,
    release_probability: float,
) -> float:
    """Compute idealized mean quantal release m = N * p_r (dimensionless).

    Represents the expected number of synaptic vesicles released per action
    potential under a simplified uniform binomial release model.
    """
    n_sites = _require_non_bool_int(release_sites, "release_sites")
    p_r = _require_finite_number(release_probability, "release_probability")
    if n_sites < 0:
        raise ValueError("release_sites must be non-negative.")
    if p_r < 0.0 or p_r > 1.0:
        raise ValueError("release_probability must lie in [0.0, 1.0].")
    return float(n_sites) * p_r
