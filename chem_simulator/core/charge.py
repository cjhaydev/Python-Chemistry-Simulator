"""Resolves element charges, including interactive prompts for elements
that have more than one possible oxidation state ("Variable" charge).
"""

from core.loader import elements


class ChargeResolver:
    """Caches user-chosen charges for 'Variable' elements within one run.

    Previously this was a bare module-level dict (`charge_cache`) mutated
    from several functions. Wrapping it in a class makes the state explicit
    and makes it trivial to reset between independent simulator runs
    (see `reset()`), or to swap in a non-interactive resolver for tests.
    """

    def __init__(self):
        self._cache: dict[str, int] = {}

    def reset(self) -> None:
        self._cache.clear()

    def clean_charge(self, charge, symbol: str) -> int:
        """Normalize a raw charge value into a plain int.

        Handles three cases from the database: a plain number, a '±n'
        string, and the literal string 'Variable' (which triggers an
        interactive prompt, cached per symbol for this run).
        """
        if charge == "Variable":
            if symbol in self._cache:
                return self._cache[symbol]
            value = self._ask_user_charge(symbol)
            self._cache[symbol] = value
            return value

        if isinstance(charge, str):
            charge = charge.replace("\u00b1", "").strip()

        try:
            return int(charge)
        except (TypeError, ValueError):
            print(f"\u26a0\ufe0f Invalid charge format for {symbol}: {charge}")
            return 0

    @staticmethod
    def _ask_user_charge(symbol: str) -> int:
        print(f"\n\u26a0\ufe0f Element [{symbol}] has multiple oxidation states!")
        possible_charges = elements[symbol]["possible_charges"]
        print("Possible charges:", possible_charges)

        while True:
            try:
                value = int(input("Choose charge: "))
                if value in possible_charges:
                    return value
                print(f"\u274c Invalid charge. Please choose from {possible_charges}.")
            except ValueError:
                print("\u274c Please enter a valid number.")
