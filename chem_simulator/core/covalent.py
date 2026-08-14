"""Covalent bonding: formula and name generation for two nonmetal symbols."""

from core.loader import elements
from core.constants import prefixes, ide_names
from core.element_utils import get_valency, lcm

# Note: the original code had a second, unreachable diatomic check here
# (it only ran when e1 == e2, which the check above already handles).
# Removed as dead code.


def covalent_formula(e1: str, e2: str):
    valence1 = get_valency(e1)
    valence2 = get_valency(e2)

    if valence1 == 0 or valence2 == 0:
        return "Valency data is missing", 0, 0

    # Same element diatomic (e.g. O + O -> O2, N + N -> N2).
    if e1 == e2:
        return f"{e1}2", 2, 2

    valence_lcm = lcm(valence1, valence2)
    sub1 = valence_lcm // valence1
    sub2 = valence_lcm // valence2

    s1_display = "" if sub1 == 1 else str(sub1)
    s2_display = "" if sub2 == 1 else str(sub2)

    return f"{e1}{s1_display}{e2}{s2_display}", sub1, sub2


def covalent_name(e1: str, e2: str, sub1: int, sub2: int) -> str:
    name1 = elements[e1]["name"]
    name2 = ide_names.get(e2, elements[e2]["name"].lower() + "ide")

    first_part = name1.lower() if sub1 == 1 else prefixes[sub1] + name1.lower()

    prefix2 = prefixes.get(sub2, "")
    second_part = prefix2 + name2

    # vowel collision fix (e.g. "monooxide" -> "monoxide")
    second_part = second_part.replace("oo", "o").replace("ao", "o")

    return f"{first_part} {second_part}"
