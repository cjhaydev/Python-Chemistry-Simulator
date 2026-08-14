"""These tests only pass because combine() no longer prints or blocks on
input() for its result — that coupling was the main thing this refactor
removed. Elements with a fixed (non-'Variable') charge are used so no
interactive prompt is triggered.
"""

from core.combine import combine


def test_ionic_sodium_chloride():
    result = combine("Na", "Cl")
    assert result.status == "ok"
    assert result.bond == "ionic"
    assert result.formula == "NaCl"
    assert result.name == "sodium chloride"


def test_ionic_polyatomic_ammonium_nitrate():
    result = combine("NH4", "NO3")
    assert result.status == "ok"
    assert result.bond == "ionic"
    assert result.formula == "NH4NO3"
    assert result.name == "ammonium nitrate"


def test_covalent_water():
    result = combine("H", "O")
    assert result.status == "ok"
    assert result.bond == "covalent"
    assert result.formula == "H2O"
    assert result.name == "dihydrogen monoxide"


def test_unknown_symbol():
    result = combine("Xx", "Cl")
    assert result.status == "not_found"


def test_noble_gas_does_not_react():
    result = combine("Ne", "Cl")
    assert result.status == "no_reaction"


def test_same_sign_does_not_react():
    # Na (+1) and K (+1) — both cations, no ionic bond, and both are
    # metals so covalent doesn't apply either.
    result = combine("Na", "K")
    assert result.status == "no_reaction"
