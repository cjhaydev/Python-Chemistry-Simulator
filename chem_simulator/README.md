# Basic Chemistry Reaction Simulator

Refactored version of the original single-file program. Behavior is
unchanged (same menu, same prompts) — only the internal organization
changed, plus two pre-existing bugs were fixed (see below).

## Structure

```
main.py                # entry point — imports & runs the menu
data/
    UpdatedPeriodicTable_UPDATED.json
core/                   # pure chemistry logic, no printing/input here
    loader.py           # loads the JSON into `elements`
    constants.py        # polyatomic ions, valencies, naming tables
    element_utils.py    # is_metal, is_polyatomic, get_charge, lcm, ...
    charge.py           # ChargeResolver: resolves "Variable" charges,
                         # replaces the old module-level charge_cache global
    ionic.py            # can_react, bond_type, ionic_formula, ionic_name
    covalent.py          # covalent_formula, covalent_name
    combine.py          # orchestrates the above, returns a CombineResult
                         # (no printing — see ui/features.py for display)
ui/                     # everything that touches the terminal
    colors.py
    display.py          # clear(), loading(), loading2() — was duplicated
                         # in main.py and pages.py before, now one copy
    pages.py             # help/credits/limitations text screens
    features.py          # chemistry_simulator(), element_info_finder(),
                          # exit_program()
    menu.py              # the main menu loop
tests/
    test_combine.py       # unit tests for the chemistry engine — possible
                           # now that combine() returns data instead of
                           # printing and blocking on input()
```

## Running

```bash
python3 main.py
```

## Running tests

```bash
pip install pytest
python3 -m pytest tests/
```

## Bugs fixed during the refactor

1. **Element Info Finder mislabeled atomic mass as atomic number.**
   The JSON has separate `number` (atomic number) and `atomic_mass`
   fields; the original code printed `atomic_mass` under the
   "Atomic number" label. Now both are shown correctly.

2. **`ionic_name` mis-assigned polyatomic cations as anions.**
   It picked the cation using `is_metal(e1)`, but polyatomic ions are
   never "metals" by that check — so a cation like `NH4` (ammonium)
   was treated as the anion, producing names like "nitrate ammonium"
   instead of "ammonium nitrate". Fixed by determining cation/anion
   from the resolved charge sign, same as `ionic_formula` already did.

## What changed structurally (no behavior change)

- Split chemistry logic (`core/`) from terminal I/O (`ui/`), so the
  reaction engine can be unit tested without simulating `input()`.
- Removed the duplicated `clear()`/`loading2()` definitions.
- Replaced the module-level `charge_cache` global with a small
  `ChargeResolver` class instantiated per `combine()` call.
- Removed dead code (an unreachable second diatomic-element check in
  `covalent_formula`, and unreachable code after a `while True: return`
  loop in the old `ask_user_change`).
- Renamed `exit()` to `exit_program()` so it no longer shadows the
  Python builtin `exit()`.
