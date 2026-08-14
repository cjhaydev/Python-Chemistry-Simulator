"""Shared terminal display helpers.

Previously `clear()` and `loading2()` were defined identically in both
main.py and pages.py. This is the single copy both now import.
"""

import os
import platform
import sys
import time


def clear() -> None:
    os.system("cls" if platform.system() == "Windows" else "clear")


def loading(seconds: int) -> None:
    print("Loading", end="")
    for _ in range(seconds):
        print(".", end="")
        sys.stdout.flush()
        time.sleep(0.2)


def loading2(seconds: int, label: str) -> None:
    print(label, end="")
    for _ in range(seconds):
        print(".", end="")
        sys.stdout.flush()
        time.sleep(0.2)
