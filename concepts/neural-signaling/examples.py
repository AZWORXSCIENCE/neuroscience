"""Educational computational models for Concept 04: Neural Signaling.

Canonical ID: neuroscience.fundamentals.neural-signaling
Version: 0.1.0
Scope: Dimensionless discrete-time threshold/integrate-and-fire classroom
models, idealized all-or-none vs. graded response comparisons, spike-train
rate/ISI summaries, and passive cable length constant. Explicitly omits
channel gating kinetics, action potential waveforms, active dendrites, and
clinical or experimental stimulation parameters.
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


def simulate_dimensionless_lif(
    inputs: Sequence[float],
    decay: float,
    threshold: float,
    v_rest: float = 0.0,
    v_reset: float = 0.0,
    refractory_steps: int = 0,
) -> dict[str, object]:
    """Simulate a dimensionless discrete-time Leaky Integrate-and-Fire (LIF) unit.

    Update rule (when not in an absolute refractory state):
        v_cand = v_rest + decay * (v_prev - v_rest) + input_t
        if v_cand >= threshold:
            spike_t = 1, v_t = v_reset, refractory_remaining = refractory_steps
        else:
            spike_t = 0, v_t = v_cand

    During an absolute refractory step (refractory_remaining > 0):
        spike_t = 0, v_t = v_reset, refractory_remaining -= 1.
    """
    if isinstance(inputs, (str, bytes)) or not isinstance(inputs, Sequence):
        raise TypeError("inputs must be a sequence of finite real numbers.")
    if len(inputs) > 2000:
        raise ValueError("Input sequence length exceeds educational bound of 2000.")

    alpha = _require_finite_number(decay, "decay")
    theta = _require_finite_number(threshold, "threshold")
    vr = _require_finite_number(v_rest, "v_rest")
    vres = _require_finite_number(v_reset, "v_reset")
    ref_n = _require_non_bool_int(refractory_steps, "refractory_steps")

    if alpha < 0.0 or alpha >= 1.0:
        raise ValueError("decay must satisfy 0.0 <= decay < 1.0.")
    if vr >= theta:
        raise ValueError("v_rest must be strictly less than threshold.")
    if vres >= theta:
        raise ValueError("v_reset must be strictly less than threshold.")
    if ref_n < 0:
        raise ValueError("refractory_steps must be non-negative.")

    v_curr = vr
    refractory_remaining = 0
    potentials: list[float] = []
    spikes: list[int] = []

    for idx, inp_raw in enumerate(inputs):
        inp = _require_finite_number(inp_raw, f"inputs[{idx}]")
        if refractory_remaining > 0:
            spikes.append(0)
            v_curr = vres
            potentials.append(v_curr)
            refractory_remaining -= 1
            continue

        v_cand = vr + alpha * (v_curr - vr) + inp
        if v_cand >= theta:
            spikes.append(1)
            v_curr = vres
            potentials.append(v_curr)
            refractory_remaining = ref_n
        else:
            spikes.append(0)
            v_curr = v_cand
            potentials.append(v_curr)

    n_steps = len(spikes)
    spike_count = sum(spikes)
    rate_per_step = (spike_count / n_steps) if n_steps > 0 else 0.0
    return {
        "potentials": potentials,
        "spikes": spikes,
        "spike_count": spike_count,
        "firing_rate_per_step": rate_per_step,
    }


def compute_firing_rate_and_isis(
    spikes: Sequence[int],
    step_duration_s: float = 1.0,
) -> dict[str, object]:
    """Compute spike count, firing rate (Hz), spike indices, and interspike intervals.

    Parameters
    ----------
    spikes : Sequence[int]
        Binary sequence of 0 (no spike) and 1 (spike) events.
    step_duration_s : float, default=1.0
        Positive duration of each discrete time bin in seconds (s).
        When step_duration_s=1.0, firing_rate_hz equals spikes per step.
    """
    if isinstance(spikes, (str, bytes)) or not isinstance(spikes, Sequence):
        raise TypeError("spikes must be a sequence of binary integers (0 or 1).")
    if len(spikes) > 2000:
        raise ValueError("spikes length exceeds educational bound of 2000.")
    dt = _require_finite_number(step_duration_s, "step_duration_s")
    if dt <= 0.0:
        raise ValueError("step_duration_s must be strictly positive.")

    spike_indices: list[int] = []
    for idx, s in enumerate(spikes):
        s_int = _require_non_bool_int(s, f"spikes[{idx}]")
        if s_int not in (0, 1):
            raise ValueError(f"spikes[{idx}] must be 0 or 1, got {s_int}.")
        if s_int == 1:
            spike_indices.append(idx)

    total_time_s = len(spikes) * dt
    spike_count = len(spike_indices)
    firing_rate_hz = (spike_count / total_time_s) if total_time_s > 0.0 else 0.0
    isis_s = [
        (spike_indices[i + 1] - spike_indices[i]) * dt
        for i in range(len(spike_indices) - 1)
    ]

    return {
        "spike_count": spike_count,
        "firing_rate_hz": firing_rate_hz,
        "spike_indices": spike_indices,
        "isis_s": isis_s,
    }


def compare_graded_vs_threshold_response(
    amplitudes: Sequence[float],
    threshold: float,
    fixed_spike_amplitude: float = 1.0,
) -> dict[str, list[float]]:
    """Contrast idealized graded response against all-or-none threshold response.

    Dimensionless educational illustration: graded responses scale linearly
    with input amplitude, whereas idealized all-or-none responses emit a fixed
    amplitude once threshold is met or exceeded.
    """
    if isinstance(amplitudes, (str, bytes)) or not isinstance(amplitudes, Sequence):
        raise TypeError("amplitudes must be a sequence of finite real numbers.")
    theta = _require_finite_number(threshold, "threshold")
    spike_amp = _require_finite_number(fixed_spike_amplitude, "fixed_spike_amplitude")
    if spike_amp <= 0.0:
        raise ValueError("fixed_spike_amplitude must be strictly positive.")

    graded: list[float] = []
    all_or_none: list[float] = []
    for idx, a_raw in enumerate(amplitudes):
        a = _require_finite_number(a_raw, f"amplitudes[{idx}]")
        graded.append(a)
        all_or_none.append(spike_amp if a >= theta else 0.0)
    return {"graded": graded, "all_or_none": all_or_none}


def passive_length_constant(r_m_ohm_m: float, r_a_ohm_per_m: float) -> float:
    """Compute idealized passive cable length constant lambda_c = sqrt(r_m / r_a) in m.

    Parameters
    ----------
    r_m_ohm_m : float
        Membrane resistance per unit length (ohm * m), strictly positive.
    r_a_ohm_per_m : float
        Axial intracellular resistance per unit length (ohm / m), strictly positive.

    Returns
    -------
    float
        Electrotonic length constant lambda_c in meters (m).
    """
    rm = _require_finite_number(r_m_ohm_m, "r_m_ohm_m")
    ra = _require_finite_number(r_a_ohm_per_m, "r_a_ohm_per_m")
    if rm <= 0.0 or ra <= 0.0:
        raise ValueError("Both r_m_ohm_m and r_a_ohm_per_m must be strictly positive.")
    return math.sqrt(rm / ra)
