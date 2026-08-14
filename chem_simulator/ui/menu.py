"""Top-level menu loop."""

from ui.colors import RED, RESET
from ui.display import clear, loading2
from ui.pages import help_menu, credits, code_limitation
from ui.features import chemistry_simulator, element_info_finder, exit_program

MENU_TEXT = """
{sep}
\U0001f9ea BASIC CHEMISTRY REACTION SIMULATOR MENU
{sep}
1. Run Chemistry Simulator
2. Element Information Finder
3. Help
4. Credits
5. Code Limitations
6. Exit
""".format(sep="-" * 50)

ACTIONS = {
    "1": chemistry_simulator,
    "2": element_info_finder,
    "3": help_menu,
    "4": credits,
    "5": code_limitation,
}


def main_menu() -> None:
    while True:
        print(MENU_TEXT)
        choice = input("\nEnter choice: ").strip()

        if choice == "6":
            exit_program()
            break

        action = ACTIONS.get(choice)
        if action is None:
            print(f"{RED}Invalid choice.{RESET}")
            loading2(3, "Try Again")
            clear()
            continue

        clear()
        action()
