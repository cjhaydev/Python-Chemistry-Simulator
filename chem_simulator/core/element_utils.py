"""Small predicate/lookup helpers shared by the ionic and covalent engines."""

import math

from core.loader import elements
from core.constants import polyatomic_ions, normal_valency


def is_polyatomic(symbol: str) -> bool:
    return symbol in polyatomic_ions


def exists(symbol: str) -> bool:
    return symbol in elements or symbol in polyatomic_ions


def is_metal(symbol: str) -> bool:
    if is_polyatomic(symbol):
        return False
    return elements.get(symbol, {}).get("metal_classification") == "Metal"


def is_noble_gas(symbol: str) -> bool:
    if is_polyatomic(symbol):
        return False
    return elements.get(symbol, {}).get("is_noble_gas", False)


def get_charge(symbol: str):
    """Raw charge value (may be an int, a '±n' string, or 'Variable')."""
    if is_polyatomic(symbol):
        return polyatomic_ions[symbol]["charge"]
    return elements.get(symbol, {}).get("charge", 0)


def get_valency(symbol: str) -> int:
    return normal_valency.get(symbol, 0)


def lcm(a: int, b: int) -> int:
    return abs(a * b) // math.gcd(a, b)
