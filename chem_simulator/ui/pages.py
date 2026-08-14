"""Static informational pages (help, credits, limitations)."""

import time

from ui.colors import YELLOW, RESET
from ui.display import clear, loading2


def help_menu() -> None:
    time.sleep(0.5)
    clear()
    print("""
\U0001f4cc HELP MENU

\U0001f9ea Chemistry Simulator:
- Combine two elements or ions
  Example: NH4 + NO3 -> ammonium nitrate

\U0001f50d Element Finder:
- Get info about elements

\u2699\ufe0f Notes:
- You can use polyatomic ions like NH4, SO4, NO3

\u274c Exit program:
- choose exit option in menu
""")
    input("\nPress Enter...")
    clear()


def credits() -> None:
    time.sleep(0.5)
    clear()

    print("""
\U0001f468\u200d\U0001f4bb CREDITS

Program: Chemistry Reaction Simulator v2 Created with Python \U0001f40d

Features:
- Ionic bonding system
- Covalent bonding system
- Polyatomic ion support
- Element information finder
- AI-style assistant logic

Made for educational chemistry simulation \U0001f680

Contributors:
-- szepiviktor (Periodic table database)

Github:
https://github.com/Bowserinator/Periodic-Table-JSON
""")

    input("\nPress Enter...")
    time.sleep(0.5)
    loading2(2, "Clearing")
    clear()


def code_limitation() -> None:
    time.sleep(0.5)
    clear()

    print(f"""\n\U0001f468\u200d\U0001f4bb CODE LIMITATIONS

{YELLOW}Binary Focus{RESET}: Limited to reactions involving only two elements or ions at a time.

{YELLOW}Simple Nomenclature{RESET}: Does not support acid naming yet.

{YELLOW}Bonding Constraints{RESET}: No expanded octets or molecular geometry.

{YELLOW}Database Dependent{RESET}: Accuracy depends on JSON file.

{YELLOW}Theoretical Results{RESET}: No temperature/pressure effects.
""")

    input("\nPress Enter...")
    time.sleep(0.5)
    loading2(2, "Clearing")
    clear()
