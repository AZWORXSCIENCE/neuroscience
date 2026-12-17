"""Educational computational models for Concept 05: Biological Neural Networks.

Canonical ID: neuroscience.fundamentals.neural-networks
Version: 0.1.0
Indexing Convention: W[i][j] denotes the dimensionless directed connection
weight from presynaptic node j to postsynaptic node i, so h_i(t) = sum_j W[i][j] * x_j(t) + b_i.
Scope: Small deterministic toy threshold-unit graphs (<= 20 nodes) for
conceptual education only. Does not model cognition, consciousness, or real
individual brain activity.
"""

from __future__ import annotations

import math
from collections.abc import Sequence

MAX_NETWORK_NODES: int = 20
MAX_SIMULATION_STEPS: int = 1000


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


def _validate_weight_matrix(weight_matrix: Sequence[Sequence[float]]) -> list[list[float]]:
    if isinstance(weight_matrix, (str, bytes)) or not isinstance(weight_matrix, Sequence):
        raise TypeError("weight_matrix must be a square 2D sequence of finite numbers.")
    n = len(weight_matrix)
    if n == 0 or n > MAX_NETWORK_NODES:
        raise ValueError(f"Network size N must be between 1 and {MAX_NETWORK_NODES}.")
    matrix: list[list[float]] = []
    for i, row in enumerate(weight_matrix):
        if isinstance(row, (str, bytes)) or not isinstance(row, Sequence):
            raise TypeError(f"Row {i} of weight_matrix must be a sequence.")
        if len(row) != n:
            raise ValueError("weight_matrix must be square (N x N).")
        matrix.append([_require_finite_number(val, f"W[{i}][{j}]") for j, val in enumerate(row)])
    return matrix


def _has_directed_cycle(adj: list[list[int]]) -> bool:
    """Detect whether a directed graph (adj[i][j]==1 means j -> i) contains any cycle."""
    n = len(adj)
    # Build forward adjacency list: outgoing[j] = list of postsynaptic targets i
    outgoing: list[list[int]] = [[] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if adj[i][j] != 0:
                outgoing[j].append(i)

    # 0 = unvisited, 1 = visiting (on DFS stack), 2 = visited
    color = [0] * n

    def dfs(u: int) -> bool:
        color[u] = 1
        for v in outgoing[u]:
            if color[v] == 1:
                return True
            if color[v] == 0 and dfs(v):
                return True
        color[u] = 2
        return False

    for node in range(n):
        if color[node] == 0 and dfs(node):
            return True
    return False


def analyze_directed_network(
    weight_matrix: Sequence[Sequence[float]],
) -> dict[str, object]:
    """Analyze connectivity motifs of a small signed directed network.

    Convention: W[i][j] != 0 denotes a directed edge j -> i (presynaptic j
    to postsynaptic i). Positive weights denote excitatory links; negative
    weights denote inhibitory links.
    """
    w = _validate_weight_matrix(weight_matrix)
    n = len(w)
    adj = [[1 if w[i][j] != 0.0 else 0 for j in range(n)] for i in range(n)]

    in_degrees = [sum(adj[i][j] for j in range(n)) for i in range(n)]
    out_degrees = [sum(adj[i][j] for i in range(n)) for j in range(n)]
    excitatory_edges = sum(1 for i in range(n) for j in range(n) if w[i][j] > 0.0)
    inhibitory_edges = sum(1 for i in range(n) for j in range(n) if w[i][j] < 0.0)
    has_cycle = _has_directed_cycle(adj)

    return {
        "node_count": n,
        "adjacency_matrix": adj,
        "in_degrees": in_degrees,
        "out_degrees": out_degrees,
        "excitatory_edge_count": excitatory_edges,
        "inhibitory_edge_count": inhibitory_edges,
        "convergent_nodes": [i for i in range(n) if in_degrees[i] >= 2],
        "divergent_nodes": [j for j in range(n) if out_degrees[j] >= 2],
        "has_recurrent_cycle": has_cycle,
        "network_class": "recurrent" if has_cycle else "feedforward",
    }


def step_threshold_network(
    state: Sequence[int],
    weight_matrix: Sequence[Sequence[float]],
    thresholds: Sequence[float],
    external_inputs: Sequence[float] | None = None,
) -> list[int]:
    """Perform one synchronous discrete-time McCulloch-Pitts threshold update.

    h_i(t) = sum_j W[i][j] * x_j(t) + b_i
    x_i(t+1) = 1 if h_i(t) >= theta_i else 0.
    """
    w = _validate_weight_matrix(weight_matrix)
    n = len(w)

    if isinstance(state, (str, bytes)) or not isinstance(state, Sequence) or len(state) != n:
        raise ValueError("state must be a binary sequence of length N.")
    x: list[int] = []
    for idx, s in enumerate(state):
        s_int = _require_non_bool_int(s, f"state[{idx}]")
        if s_int not in (0, 1):
            raise ValueError(f"state[{idx}] must be 0 or 1.")
        x.append(s_int)

    if isinstance(thresholds, (str, bytes)) or not isinstance(thresholds, Sequence) or len(thresholds) != n:
        raise ValueError("thresholds must be a sequence of length N.")
    thetas = [_require_finite_number(t, f"thresholds[{i}]") for i, t in enumerate(thresholds)]

    if external_inputs is None:
        ext = [0.0] * n
    else:
        if isinstance(external_inputs, (str, bytes)) or not isinstance(external_inputs, Sequence) or len(external_inputs) != n:
            raise ValueError("external_inputs must be None or a sequence of length N.")
        ext = [_require_finite_number(b, f"external_inputs[{i}]") for i, b in enumerate(external_inputs)]

    next_state: list[int] = []
    for i in range(n):
        h_i = sum(w[i][j] * x[j] for j in range(n)) + ext[i]
        next_state.append(1 if h_i >= thetas[i] else 0)
    return next_state


def simulate_threshold_network(
    initial_state: Sequence[int],
    weight_matrix: Sequence[Sequence[float]],
    thresholds: Sequence[float],
    steps: int,
    external_inputs: Sequence[float] | None = None,
) -> dict[str, object]:
    """Simulate a bounded synchronous discrete-time threshold network trajectory."""
    n_steps = _require_non_bool_int(steps, "steps")
    if n_steps < 0 or n_steps > MAX_SIMULATION_STEPS:
        raise ValueError(f"steps must be between 0 and {MAX_SIMULATION_STEPS}.")

    w = _validate_weight_matrix(weight_matrix)
    n = len(w)

    # Validate initial state using a lightweight check matching step_threshold_network
    if isinstance(initial_state, (str, bytes)) or not isinstance(initial_state, Sequence) or len(initial_state) != n:
        raise ValueError("initial_state must be a binary sequence of length N.")
    curr = []
    for idx, s in enumerate(initial_state):
        s_int = _require_non_bool_int(s, f"initial_state[{idx}]")
        if s_int not in (0, 1):
            raise ValueError(f"initial_state[{idx}] must be 0 or 1.")
        curr.append(s_int)

    # Validate thresholds/external_inputs even when steps == 0
    _ = step_threshold_network(curr, w, thresholds, external_inputs)

    trajectory: list[list[int]] = [list(curr)]
    for _ in range(n_steps):
        curr = step_threshold_network(curr, w, thresholds, external_inputs)
        trajectory.append(list(curr))

    pop_activity = [sum(st) / n for st in trajectory]
    is_fixed = (len(trajectory) >= 2 and trajectory[-1] == trajectory[-2])

    return {
        "trajectory": trajectory,
        "population_activity": pop_activity,
        "final_state": trajectory[-1],
        "is_fixed_point": is_fixed,
    }
