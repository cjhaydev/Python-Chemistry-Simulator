"""Entry point for the Basic Chemistry Reaction Simulator.

All logic lives in core/ (chemistry engine) and ui/ (terminal
presentation). This file just wires them together.
"""

from ui.menu import main_menu

if __name__ == "__main__":
    main_menu()
