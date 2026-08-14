"""Ionic bonding: can two symbols react ionically, and if so what's the
resulting formula and name.
"""

from core.loader import elements
from core.constants import polyatomic_ions, roman, nonmetal_name
from core.element_utils import is_metal, is_noble_gas, is_polyatomic, get_charge, lcm
from core.charge import ChargeResolver


def can_react(e1: str, e2: str, resolver: ChargeResolver) -> bool:
    if is_noble_gas(e1) or is_noble_gas(e2):
        return False

    # same element nonmetal diatomic (e.g. Cl + Cl) is handled as covalent,
    # not ionic, so it's always allowed to proceed past this check.
    if e1 == e2 and not is_metal(e1):
        return True

    c1 = resolver.clean_charge(get_charge(e1), e1)
    c2 = resolver.clean_charge(get_charge(e2), e2)

    # If multiplying the charges gives a positive result, they're the same
    # sign (both cations or both anions) and won't form an ionic bond.
    if (c1 * c2) > 0:
        return False

    return True


def bond_type(e1: str, e2: str) -> str:
    if is_polyatomic(e1) or is_polyatomic(e2):
        return "ionic"

    metal1 = is_metal(e1)
    metal2 = is_metal(e2)

    if metal1 != metal2:
        return "ionic"
    if not metal1 and not metal2:
        return "covalent"
    return "unknown"


def ionic_formula(e1: str, e2: str, resolver: ChargeResolver):
    charge1 = resolver.clean_charge(get_charge(e1), e1)
    charge2 = resolver.clean_charge(get_charge(e2), e2)

    # Whichever symbol is positive is the cation.
    if charge1 > 0:
        cation, anion = e1, e2
        cation_charge, anion_charge = charge1, abs(charge2)
    else:
        cation, anion = e2, e1
        cation_charge, anion_charge = charge2, abs(charge1)

    charge_lcm = lcm(cation_charge, anion_charge)

    sub1 = charge_lcm // cation_charge
    sub2 = charge_lcm // anion_charge

    res_cat = f"({cation})" if is_polyatomic(cation) and sub1 > 1 else cation
    res_an = f"({anion})" if is_polyatomic(anion) and sub2 > 1 else anion

    s1_display = "" if sub1 == 1 else str(sub1)
    s2_display = "" if sub2 == 1 else str(sub2)

    return f"{res_cat}{s1_display}{res_an}{s2_display}", charge1, charge2


def ionic_name(e1: str, e2: str, charge1: int, charge2: int) -> str:
    # Determine cation/anion by charge sign (matches ionic_formula's logic).
    # NOTE: the original code used `is_metal(e1)` here, which mis-assigns
    # polyatomic cations like NH4 as the anion (is_metal() is False for
    # any polyatomic ion), producing "nitrate ammonium" instead of
    # "ammonium nitrate". Fixed by using the already-resolved charge sign.
    if charge1 > 0:
        cation, anion, metal_charge = e1, e2, charge1
    else:
        cation, anion, metal_charge = e2, e1, charge2

    if is_polyatomic(cation):
        metal_name = polyatomic_ions[cation]["name"]
    else:
        metal_name = elements[cation]["name"].lower()
        if elements[cation]["charge"] == "Variable":
            metal_name += f"({roman[metal_charge]})"

    if is_polyatomic(anion):
        anion_name = polyatomic_ions[anion]["name"]
    else:
        anion_name = nonmetal_name.get(anion, anion.lower() + "ide")

    return f"{metal_name} {anion_name}"
