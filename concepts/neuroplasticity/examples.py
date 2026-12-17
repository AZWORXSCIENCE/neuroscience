"""Educational computational models for Concept 06: Neuroplasticity.

Canonical ID: neuroscience.fundamentals.neuroplasticity
Version: 0.1.0
Scope: Small synthetic, dimensionless, bounded mathematical abstractions of
Hebbian correlation updates, Oja's normalized rule, and multiplicative
homeostatic scaling. Explicitly distinct from full biological learning,
clinical neurorehabilitation, or experimental LTP/LTD induction protocols.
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


def bounded_hebbian_step(
    weights: Sequence[float],
    pre_activity: Sequence[float],
    post_activity: float,
    learning_rate: float,
    decay_rate: float = 0.0,
    w_min: float = 0.0,
    w_max: float = 1.0,
) -> list[float]:
    """Perform one bounded leaky Hebbian weight update (dimensionless).

    Formula:
        w_i(t+1) = clip((1 - gamma) * w_i(t) + eta * x_i * y, w_min, w_max)
    """
    if isinstance(weights, (str, bytes)) or not isinstance(weights, Sequence):
        raise TypeError("weights must be a sequence of finite real numbers.")
    if isinstance(pre_activity, (str, bytes)) or not isinstance(pre_activity, Sequence):
        raise TypeError("pre_activity must be a sequence of finite real numbers.")
    if len(weights) == 0 or len(weights) != len(pre_activity):
        raise ValueError("weights and pre_activity must be non-empty and equal length.")
    if len(weights) > 100:
        raise ValueError("Weight vector length exceeds educational bound of 100.")

    y = _require_finite_number(post_activity, "post_activity")
    eta = _require_finite_number(learning_rate, "learning_rate")
    gamma = _require_finite_number(decay_rate, "decay_rate")
    lo = _require_finite_number(w_min, "w_min")
    hi = _require_finite_number(w_max, "w_max")

    if eta < 0.0:
        raise ValueError("learning_rate must be non-negative.")
    if gamma < 0.0 or gamma > 1.0:
        raise ValueError("decay_rate must lie in [0.0, 1.0].")
    if lo > hi:
        raise ValueError("w_min must be <= w_max.")

    updated: list[float] = []
    for idx, (w_raw, x_raw) in enumerate(zip(weights, pre_activity)):
        w_i = _require_finite_number(w_raw, f"weights[{idx}]")
        x_i = _require_finite_number(x_raw, f"pre_activity[{idx}]")
        w_next = (1.0 - gamma) * w_i + eta * x_i * y
        w_clipped = min(max(w_next, lo), hi)
        updated.append(w_clipped)
    return updated


def simulate_bounded_hebbian_network(
    initial_weights: Sequence[float],
    pre_sequence: Sequence[Sequence[float]],
    threshold: float,
    learning_rate: float,
    decay_rate: float = 0.05,
    w_min: float = 0.0,
    w_max: float = 1.0,
) -> dict[str, object]:
    """Simulate a single-postsynaptic-unit bounded Hebbian learning trajectory.

    At each step t:
        h_t = sum_i w_i(t) * x_i(t)
        y_t = 1.0 if h_t >= threshold else 0.0
        w(t+1) = bounded_hebbian_step(w(t), x(t), y_t, learning_rate, decay_rate, w_min, w_max)
    """
    if isinstance(initial_weights, (str, bytes)) or not isinstance(initial_weights, Sequence) or len(initial_weights) == 0:
        raise ValueError("initial_weights must be a non-empty sequence.")
    if isinstance(pre_sequence, (str, bytes)) or not isinstance(pre_sequence, Sequence):
        raise TypeError("pre_sequence must be a sequence of input vectors.")
    if len(pre_sequence) > 500:
        raise ValueError("pre_sequence length exceeds educational bound of 500.")

    theta = _require_finite_number(threshold, "threshold")
    curr_w = [_require_finite_number(w, f"initial_weights[{i}]") for i, w in enumerate(initial_weights)]
    lo = _require_finite_number(w_min, "w_min")
    hi = _require_finite_number(w_max, "w_max")
    if lo > hi:
        raise ValueError("w_min must be <= w_max.")

    # Validate hyperparameters via bounded_hebbian_step check if sequence is empty
    _ = bounded_hebbian_step(curr_w, [0.0] * len(curr_w), 0.0, learning_rate, decay_rate, lo, hi)

    weight_history: list[list[float]] = [list(curr_w)]
    post_outputs: list[float] = []

    for step_idx, pre_vec in enumerate(pre_sequence):
        if isinstance(pre_vec, (str, bytes)) or not isinstance(pre_vec, Sequence) or len(pre_vec) != len(curr_w):
            raise ValueError(f"pre_sequence[{step_idx}] must match length of initial_weights.")
        x_vec = [_require_finite_number(v, f"pre_sequence[{step_idx}][{j}]") for j, v in enumerate(pre_vec)]
        drive = sum(w_i * x_i for w_i, x_i in zip(curr_w, x_vec))
        y_t = 1.0 if drive >= theta else 0.0
        post_outputs.append(y_t)
        curr_w = bounded_hebbian_step(curr_w, x_vec, y_t, learning_rate, decay_rate, lo, hi)
        weight_history.append(list(curr_w))

    return {
        "weight_history": weight_history,
        "post_outputs": post_outputs,
        "final_weights": curr_w,
    }


def oja_hebbian_step(
    weights: Sequence[float],
    pre_activity: Sequence[float],
    learning_rate: float,
) -> list[float]:
    """Perform one step of Oja's normalized Hebbian rule (Oja, 1982).

    Formula:
        y = sum_i w_i * x_i
        w_i(t+1) = w_i(t) + eta * (x_i * y - (y ** 2) * w_i(t))

    The quadratic feedback term -(y^2)*w_i provides self-limiting weight
    stabilization toward unit Euclidean norm ||w||_2 = 1 for small eta > 0.
    """
    if isinstance(weights, (str, bytes)) or not isinstance(weights, Sequence):
        raise TypeError("weights must be a sequence of finite real numbers.")
    if isinstance(pre_activity, (str, bytes)) or not isinstance(pre_activity, Sequence):
        raise TypeError("pre_activity must be a sequence of finite real numbers.")
    if len(weights) == 0 or len(weights) != len(pre_activity):
        raise ValueError("weights and pre_activity must be non-empty and equal length.")

    eta = _require_finite_number(learning_rate, "learning_rate")
    if eta < 0.0 or eta > 0.5:
        raise ValueError("learning_rate must lie in [0.0, 0.5] for numerical stability.")

    w_vec = [_require_finite_number(w, f"weights[{i}]") for i, w in enumerate(weights)]
    x_vec = [_require_finite_number(x, f"pre_activity[{i}]") for i, x in enumerate(pre_activity)]

    y = sum(w_i * x_i for w_i, x_i in zip(w_vec, x_vec))
    return [w_i + eta * (x_i * y - (y * y) * w_i) for w_i, x_i in zip(w_vec, x_vec)]


def multiplicative_homeostatic_scaling(
    weights: Sequence[float],
    observed_rate: float,
    target_rate: float,
    min_scale: float = 0.5,
    max_scale: float = 2.0,
) -> dict[str, object]:
    """Apply bounded multiplicative synaptic scaling preserving relative weight ratios.

    Formula:
        scale_factor = clip(target_rate / observed_rate, min_scale, max_scale)
        w_i_scaled = scale_factor * w_i
    """
    if isinstance(weights, (str, bytes)) or not isinstance(weights, Sequence) or len(weights) == 0:
        raise ValueError("weights must be a non-empty sequence of finite numbers.")
    r_obs = _require_finite_number(observed_rate, "observed_rate")
    r_tgt = _require_finite_number(target_rate, "target_rate")
    s_min = _require_finite_number(min_scale, "min_scale")
    s_max = _require_finite_number(max_scale, "max_scale")

    if r_obs <= 0.0 or r_tgt <= 0.0:
        raise ValueError("observed_rate and target_rate must be strictly positive.")
    if s_min <= 0.0 or s_min > s_max:
        raise ValueError("Scale bounds must satisfy 0 < min_scale <= max_scale.")

    w_vec = [_require_finite_number(w, f"weights[{i}]") for i, w in enumerate(weights)]
    raw_scale = r_tgt / r_obs
    scale = min(max(raw_scale, s_min), s_max)
    scaled = [scale * w_i for w_i in w_vec]

    return {
        "scale_factor": scale,
        "scaled_weights": scaled,
    }
