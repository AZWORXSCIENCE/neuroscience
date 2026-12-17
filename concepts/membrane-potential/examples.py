"""Educational computational models for Concept 02: Membrane Potential.

Canonical ID: neuroscience.fundamentals.membrane-potential
Version: 0.1.0
Voltage Sign Convention: V_m = V_in - V_out (extracellular reference = 0 V).
Physical Constants: Exact SI 2019 (CODATA) definitions for R and F.
Scope: Idealized, hypothetical educational electrochemical calculations only.
"""

from __future__ import annotations

import math

# Exact SI 2019 constants (BIPM SI Brochure, 9th ed., 2019):
AVOGADRO_CONSTANT: float = 6.02214076e23          # mol^-1 (exact)
ELEMENTARY_CHARGE: float = 1.602176634e-19        # C (exact)
BOLTZMANN_CONSTANT: float = 1.380649e-23          # J K^-1 (exact)
GAS_CONSTANT: float = AVOGADRO_CONSTANT * BOLTZMANN_CONSTANT      # 8.31446261815324 J mol^-1 K^-1
FARADAY_CONSTANT: float = AVOGADRO_CONSTANT * ELEMENTARY_CHARGE   # 96485.3321233100184 C mol^-1

_VOLTAGE_SCALE_TO_V: dict[str, float] = {
    "V": 1.0,
    "mV": 1e-3,
    "uV": 1e-6,
}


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


def membrane_potential_mv(v_in_mv: float, v_out_mv: float = 0.0) -> float:
    """Compute membrane potential V_m = V_in - V_out in millivolts (mV).

    Parameters
    ----------
    v_in_mv : float
        Intracellular electrical potential in mV.
    v_out_mv : float, default=0.0
        Extracellular reference electrical potential in mV.

    Returns
    -------
    float
        Transmembrane potential difference V_m in mV.
    """
    v_in = _require_finite_number(v_in_mv, "v_in_mv")
    v_out = _require_finite_number(v_out_mv, "v_out_mv")
    return v_in - v_out


def convert_voltage(value: float, from_unit: str, to_unit: str) -> float:
    """Convert an electrical potential between 'V', 'mV', and 'uV'."""
    val = _require_finite_number(value, "value")
    if not isinstance(from_unit, str) or not isinstance(to_unit, str):
        raise TypeError("from_unit and to_unit must be strings.")
    if from_unit not in _VOLTAGE_SCALE_TO_V:
        raise ValueError(f"Unsupported unit: {from_unit!r}. Use 'V', 'mV', or 'uV'.")
    if to_unit not in _VOLTAGE_SCALE_TO_V:
        raise ValueError(f"Unsupported unit: {to_unit!r}. Use 'V', 'mV', or 'uV'.")
    volts = val * _VOLTAGE_SCALE_TO_V[from_unit]
    return volts / _VOLTAGE_SCALE_TO_V[to_unit]


def nernst_potential_mv(
    c_out_mm: float,
    c_in_mm: float,
    valence: int,
    temperature_k: float = 310.15,
) -> float:
    """Compute ideal single-ion Nernst equilibrium potential in millivolts (mV).

    Formula: E_ion = (R * T / (z * F)) * ln(c_out / c_in) * 1000.

    Assumes ideal dilute solutions (activities approximated by concentrations),
    selective permeability to a single ion species, and thermodynamic equilibrium.
    """
    c_out = _require_finite_number(c_out_mm, "c_out_mm")
    c_in = _require_finite_number(c_in_mm, "c_in_mm")
    z = _require_non_bool_int(valence, "valence")
    temp = _require_finite_number(temperature_k, "temperature_k")

    if c_out <= 0.0 or c_in <= 0.0:
        raise ValueError("Ion concentrations must be strictly positive.")
    if z == 0:
        raise ValueError("Ion valence z must be a nonzero integer.")
    if temp <= 0.0:
        raise ValueError("Absolute temperature_k must be strictly positive (in K).")

    e_volts = (GAS_CONSTANT * temp / (z * FARADAY_CONSTANT)) * math.log(c_out / c_in)
    return 1000.0 * e_volts


def ghk_voltage_mv(
    p_k: float,
    k_out_mm: float,
    k_in_mm: float,
    p_na: float,
    na_out_mm: float,
    na_in_mm: float,
    p_cl: float,
    cl_out_mm: float,
    cl_in_mm: float,
    temperature_k: float = 310.15,
) -> float:
    """Compute steady-state monovalent Goldman-Hodgkin-Katz (GHK) potential (mV).

    Formula:
        V_m = (R * T / F) * ln(
            (P_K*[K+]_out + P_Na*[Na+]_out + P_Cl*[Cl-]_in) /
            (P_K*[K+]_in  + P_Na*[Na+]_in  + P_Cl*[Cl-]_out)
        ) * 1000.

    Assumes constant electric field across a homogeneous membrane, independent
    passive electrodiffusion of monovalent ions (K+, Na+, Cl-), and zero net
    transmembrane ionic current (non-equilibrium steady state).
    """
    pk = _require_finite_number(p_k, "p_k")
    ko = _require_finite_number(k_out_mm, "k_out_mm")
    ki = _require_finite_number(k_in_mm, "k_in_mm")
    pna = _require_finite_number(p_na, "p_na")
    nao = _require_finite_number(na_out_mm, "na_out_mm")
    nai = _require_finite_number(na_in_mm, "na_in_mm")
    pcl = _require_finite_number(p_cl, "p_cl")
    clo = _require_finite_number(cl_out_mm, "cl_out_mm")
    cli = _require_finite_number(cl_in_mm, "cl_in_mm")
    temp = _require_finite_number(temperature_k, "temperature_k")

    if temp <= 0.0:
        raise ValueError("Absolute temperature_k must be strictly positive (in K).")
    if min(pk, pna, pcl) < 0.0:
        raise ValueError("Relative permeabilities must be non-negative.")
    if min(ko, ki, nao, nai, clo, cli) < 0.0:
        raise ValueError("Ion concentrations must be non-negative.")

    numerator = pk * ko + pna * nao + pcl * cli
    denominator = pk * ki + pna * nai + pcl * clo
    if numerator <= 0.0 or denominator <= 0.0:
        raise ValueError(
            "GHK numerator and denominator must both be strictly positive."
        )

    v_volts = (GAS_CONSTANT * temp / FARADAY_CONSTANT) * math.log(numerator / denominator)
    return 1000.0 * v_volts


def membrane_charge_coulombs(capacitance_f: float, voltage_v: float) -> float:
    """Compute stored transmembrane charge Q = C_m * V_m in Coulombs (C)."""
    c_m = _require_finite_number(capacitance_f, "capacitance_f")
    v_m = _require_finite_number(voltage_v, "voltage_v")
    if c_m <= 0.0:
        raise ValueError("capacitance_f must be strictly positive (in Farads).")
    return c_m * v_m


def classify_potential_shift(
    v_initial_mv: float,
    v_final_mv: float,
    tol_mv: float = 1e-12,
) -> str:
    """Classify a membrane potential change under V_m = V_in - V_out convention."""
    v0 = _require_finite_number(v_initial_mv, "v_initial_mv")
    v1 = _require_finite_number(v_final_mv, "v_final_mv")
    tol = _require_finite_number(tol_mv, "tol_mv")
    if tol < 0.0:
        raise ValueError("tol_mv must be non-negative.")
    delta = v1 - v0
    if delta > tol:
        return "depolarization"
    if delta < -tol:
        return "hyperpolarization"
    return "no_change"
