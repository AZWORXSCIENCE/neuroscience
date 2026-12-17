"""Educational computational models for Concept 01: Neuron Structure.

Canonical ID: neuroscience.fundamentals.neuron-structure
Version: 0.1.0
Scope: Nonclinical, qualitative structural classification and synthetic
compartment-topology checks. No empirical biological laws or clinical metrics
are invented or implied.
"""

from __future__ import annotations

from collections.abc import Sequence

CANONICAL_COMPARTMENT_ORDER: tuple[str, ...] = (
    "dendrite",
    "soma",
    "axon_initial_segment",
    "axon",
    "node_of_ranvier",
    "axon_terminal",
)

_COMPARTMENT_RANK: dict[str, int] = {
    "dendrite": 0,
    "soma": 1,
    "axon_initial_segment": 2,
    "axon": 3,
    "node_of_ranvier": 3,
    "axon_terminal": 4,
}


def _require_non_bool_int(value: object, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer (not bool).")
    return value


def classify_neuron_morphology(
    dendrite_roots: int,
    axon_count: int,
    fused_stem: bool = False,
) -> str:
    """Classify an idealized neuron schematic by primary neurite topology.

    Parameters
    ----------
    dendrite_roots : int
        Number of distinct primary dendritic trunks arising from the soma (>= 0).
    axon_count : int
        Number of primary axons arising from the soma (0 or 1 in idealized classes).
    fused_stem : bool, default=False
        Whether a single primary stem bifurcates into peripheral and central
        axonal branches (characteristic of mammalian dorsal root ganglion
        pseudounipolar sensory neurons).

    Returns
    -------
    str
        One of ``"anaxonic"``, ``"pseudounipolar"``, ``"unipolar"``,
        ``"bipolar"``, or ``"multipolar"``.

    Notes
    -----
    This is a conceptual educational taxonomy, not an exhaustive biological
    classifier. Real neurons exhibit wide morphological diversity beyond
    simplified textbook prototypes.
    """
    dendrite_roots = _require_non_bool_int(dendrite_roots, "dendrite_roots")
    axon_count = _require_non_bool_int(axon_count, "axon_count")
    if not isinstance(fused_stem, bool):
        raise TypeError("fused_stem must be a bool.")

    if dendrite_roots < 0:
        raise ValueError("dendrite_roots must be non-negative.")
    if axon_count not in (0, 1):
        raise ValueError("axon_count must be 0 or 1 in this idealized taxonomy.")
    if dendrite_roots == 0 and axon_count == 0:
        raise ValueError("A neuron must have at least one neurite (axon or dendrite).")
    if fused_stem:
        if dendrite_roots != 0 or axon_count != 1:
            raise ValueError(
                "fused_stem=True applies only when dendrite_roots == 0 and axon_count == 1."
            )
        return "pseudounipolar"

    if axon_count == 0:
        return "anaxonic"
    if dendrite_roots == 0:
        return "unipolar"
    if dendrite_roots == 1:
        return "bipolar"
    return "multipolar"


def validate_compartment_pathway(
    compartments: Sequence[str],
    myelinated: bool = False,
) -> dict[str, object]:
    """Check whether a compartment sequence follows canonical multipolar polarity.

    Parameters
    ----------
    compartments : Sequence[str]
        Ordered sequence of compartment identifiers drawn from
        ``CANONICAL_COMPARTMENT_ORDER``.
    myelinated : bool, default=False
        Whether the modeled axon includes myelin internodes and nodes of Ranvier.

    Returns
    -------
    dict[str, object]
        Dictionary summarizing canonical ordering, presence of the axon initial
        segment (AIS), compartment count, and normalized sequence.
    """
    if not isinstance(myelinated, bool):
        raise TypeError("myelinated must be a bool.")
    if isinstance(compartments, (str, bytes)) or not isinstance(compartments, Sequence):
        raise TypeError("compartments must be a sequence of compartment name strings.")
    if len(compartments) == 0:
        raise ValueError("compartments must not be empty.")

    normalized: list[str] = []
    for item in compartments:
        if not isinstance(item, str):
            raise TypeError("Each compartment label must be a string.")
        key = item.strip().lower()
        if key not in _COMPARTMENT_RANK:
            raise ValueError(f"Unknown compartment label: {item!r}.")
        if key == "node_of_ranvier" and not myelinated:
            raise ValueError(
                "node_of_ranvier requires myelinated=True in this schematic model."
            )
        normalized.append(key)

    ranks = [_COMPARTMENT_RANK[c] for c in normalized]
    is_canonical = all(ranks[i] <= ranks[i + 1] for i in range(len(ranks) - 1))

    return {
        "is_canonical_order": is_canonical,
        "includes_ais": "axon_initial_segment" in normalized,
        "compartment_count": len(normalized),
        "sequence": normalized,
    }


def match_myelinating_glia(nervous_system_division: str) -> dict[str, str]:
    """Map an anatomical division (CNS or PNS) to its primary myelinating glia.

    Parameters
    ----------
    nervous_system_division : str
        Either ``"CNS"`` (central nervous system) or ``"PNS"`` (peripheral
        nervous system), case-insensitive.

    Returns
    -------
    dict[str, str]
        Conceptual mapping of glial cell type and myelination stoichiometry.
    """
    if not isinstance(nervous_system_division, str):
        raise TypeError("nervous_system_division must be a string.")
    division = nervous_system_division.strip().upper()
    if division == "CNS":
        return {
            "division": "CNS",
            "glia_type": "oligodendrocyte",
            "wrapping_pattern": "multiple_internodes_across_one_or_more_axons",
            "gap_structure": "node_of_ranvier",
        }
    if division == "PNS":
        return {
            "division": "PNS",
            "glia_type": "schwann_cell",
            "wrapping_pattern": "single_internode_on_one_axon",
            "gap_structure": "node_of_ranvier",
        }
    raise ValueError("nervous_system_division must be 'CNS' or 'PNS'.")


def summarize_synthetic_compartment_graph(
    nodes: Sequence[str],
    directed_edges: Sequence[Sequence[str]],
) -> dict[str, object]:
    """Summarize topology of a small synthetic structural connectivity diagram.

    Parameters
    ----------
    nodes : Sequence[str]
        Unique non-empty node labels (max 20 nodes for bounded classroom use).
    directed_edges : Sequence[Sequence[str]]
        Pairs ``(source, target)`` denoting directed conceptual links.

    Returns
    -------
    dict[str, object]
        Deterministic counts of nodes, edges, in-degrees, out-degrees,
        root (in-degree 0) nodes, and terminal (out-degree 0) nodes.
    """
    if isinstance(nodes, (str, bytes)) or not isinstance(nodes, Sequence):
        raise TypeError("nodes must be a sequence of strings.")
    if isinstance(directed_edges, (str, bytes)) or not isinstance(directed_edges, Sequence):
        raise TypeError("directed_edges must be a sequence of (source, target) pairs.")
    if len(nodes) == 0 or len(nodes) > 20:
        raise ValueError("nodes must contain between 1 and 20 items.")

    node_list: list[str] = []
    seen: set[str] = set()
    for n in nodes:
        if not isinstance(n, str) or not n.strip():
            raise ValueError("Every node label must be a non-empty string.")
        if n in seen:
            raise ValueError(f"Duplicate node label: {n!r}.")
        seen.add(n)
        node_list.append(n)

    in_deg: dict[str, int] = {n: 0 for n in node_list}
    out_deg: dict[str, int] = {n: 0 for n in node_list}
    edge_set: set[tuple[str, str]] = set()

    for edge in directed_edges:
        if isinstance(edge, (str, bytes)) or not isinstance(edge, Sequence) or len(edge) != 2:
            raise ValueError("Each edge must be a 2-element (source, target) sequence.")
        src, dst = edge[0], edge[1]
        if src not in seen or dst not in seen:
            raise ValueError(f"Edge ({src!r}, {dst!r}) references an unknown node.")
        if src == dst:
            raise ValueError(f"Self-loop on node {src!r} is not permitted in this diagram.")
        pair = (src, dst)
        if pair in edge_set:
            raise ValueError(f"Duplicate directed edge: {pair!r}.")
        edge_set.add(pair)
        out_deg[src] += 1
        in_deg[dst] += 1

    return {
        "node_count": len(node_list),
        "edge_count": len(edge_set),
        "in_degrees": in_deg,
        "out_degrees": out_deg,
        "root_nodes": [n for n in node_list if in_deg[n] == 0],
        "terminal_nodes": [n for n in node_list if out_deg[n] == 0],
    }
