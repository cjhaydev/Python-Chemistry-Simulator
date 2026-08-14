"""Interactive menu features: run a reaction, look up an element, exit."""

import random
import time

from core.loader import elements
from core.combine import combine
from ui.colors import GREEN, RED, YELLOW, RESET
from ui.display import clear, loading, loading2

EXIT_MESSAGES = [
    "Lab session ended. All data saved. Goodbye! \U0001f9ea",
    "Goodbye! We'll miss you periodically. \u269b\ufe0f",
    "Reaction complete! Finalizing equilibrium... Goodbye! \u2728",
    "De-atomizing session... System shutdown [OK]",
    "If you're not part of the solution, you're part of the precipitate! Farewell! \u2697\ufe0f",
    "Goodbye! Keep an eye on your valence electrons! \u26a1",
    "Neutralizing laboratory environment... Done. see you! \U0001f9a4",
    "Session closed. Keep exploring the world of atoms! \U0001f30d",
]


def _display_combine_result(result) -> None:
    """Render a core.combine.CombineResult to the terminal."""
    if result.status == "not_found":
        print("\n\nSymbol not found in database")
        return
    if result.status == "no_reaction":
        print(f"\n{YELLOW}{result.e1} and {result.e2} won't react this way{RESET}.")
        return
    if result.status == "unknown_bond":
        print("Unknown bond type")
        return

    print()
    time.sleep(0.5)
    print(f"\n{GREEN}Reaction Successful!{RESET}")
    print(f"Bond: {result.bond}")
    print(f"Formula: {result.formula}")
    print(f"Name: {result.name}")


def chemistry_simulator() -> None:
    time.sleep(0.5)
    clear()
    print("\n\U0001f9ea CHEMISTRY SIMULATOR")
    e1 = input("Enter first element symbol: ").strip()
    e2 = input("Enter second element symbol: ").strip()

    loading(3)
    result = combine(e1, e2)
    _display_combine_result(result)

    input("\nPress Enter...")
    time.sleep(0.5)
    loading2(2, "Clearing")
    clear()


def element_info_finder() -> None:
    clear()
    print("\n\U0001f50d ELEMENT INFORMATION FINDER")

    symbol = input("Enter element symbol: ").strip().replace("(", "").replace(")", "")

    if symbol not in elements:
        print(f"\n{RED}Invalid input{RESET}: element not found in the periodic table data.")
        input("\nPress Enter...")
        clear()
        return

    el = elements[symbol]

    loading(3)
    print("\nDone!")

    print(f"\nName: {GREEN}{el['name']}{RESET}")
    print(f"Symbol: {GREEN}{symbol}{RESET}")
    print(f"Atomic number: {GREEN}{el['number']}{RESET}")
    print(f"Atomic mass: {GREEN}{el['atomic_mass']}{RESET}")

    print(f"Classification: {GREEN}{el['metal_classification']}{RESET}")
    charge = el.get("charge", "Variable")
    print(f"Charge: {GREEN}{charge}{RESET}")

    print("\nIf charge is variable: ")
    print(f"Possible Charges: {GREEN}{el['possible_charges']}{RESET}\n")
    print(f"Color: {GREEN}{el['color']}{RESET}")
    print(f"Phase: {GREEN} {el['phase']}{RESET}")
    print(f"Electron Configuration:{YELLOW} {el['electron_configuration']}{RESET}")
    print(f"Electron Configuration Semantic:{YELLOW} {el['electron_configuration_semantic']}{RESET}")
    print(f"\nDiscovered: {GREEN}{el['discovered_by']} {RESET}")
    print()

    input("\nPress Enter...")
    clear()


def exit_program() -> None:
    """Run the exit sequence. Named to avoid shadowing the `exit` builtin."""
    clear()
    selected_message = random.choice(EXIT_MESSAGES)

    loading2(3, "Shutting down")
    print(f"\n{selected_message}")
