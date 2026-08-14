"""Top-level chemistry pipeline.

This module deliberately does NOT print anything. `combine()` returns a
CombineResult describing what happened; the UI layer (ui/features.py)
decides how to display it. This split is what makes the chemistry engine
unit-testable and reusable outside a terminal.
"""

from dataclasses import dataclass
from typing import Optional

from core.element_utils import exists
from core.charge import ChargeResolver
from core.ionic import can_react, bond_type, ionic_formula, ionic_name
from core.covalent import covalent_formula, covalent_name


@dataclass
class CombineResult:
    status: str  # "ok" | "not_found" | "no_reaction" | "unknown_bond"
    e1: str
    e2: str
    bond: Optional[str] = None
    formula: Optional[str] = None
    name: Optional[str] = None


def combine(e1: str, e2: str) -> CombineResult:
    # Fresh resolver each call: variable-charge choices shouldn't leak
    # between independent combine() calls, matching the original behavior
    # of clearing charge_cache at the start of every run.
    resolver = ChargeResolver()

    if not exists(e1) or not exists(e2):
        return CombineResult(status="not_found", e1=e1, e2=e2)

    if not can_react(e1, e2, resolver):
        return CombineResult(status="no_reaction", e1=e1, e2=e2)

    bond = bond_type(e1, e2)

    if bond == "ionic":
        formula, charge1, charge2 = ionic_formula(e1, e2, resolver)
        name = ionic_name(e1, e2, charge1, charge2)
    elif bond == "covalent":
        formula, sub1, sub2 = covalent_formula(e1, e2)
        name = covalent_name(e1, e2, sub1, sub2)
    else:
        return CombineResult(status="unknown_bond", e1=e1, e2=e2)

    return CombineResult(status="ok", e1=e1, e2=e2, bond=bond, formula=formula, name=name)
