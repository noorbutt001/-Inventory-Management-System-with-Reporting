# utils.py
"""Helper functions: input validation, barcode simulation, formatting."""

import random
import string
from config import Color


def colored(text, color):
    return f"{color}{text}{Color.RESET}"


def input_int(prompt, min_val=0, max_val=None):
    """Validated integer input."""
    while True:
        try:
            val = int(input(prompt).strip())
            if val < min_val:
                print(colored(f"⚠ Value must be >= {min_val}", Color.RED))
                continue
            if max_val is not None and val > max_val:
                print(colored(f"⚠ Value must be <= {max_val}", Color.RED))
                continue
            return val
        except ValueError:
            print(colored("⚠ Please enter a valid integer.", Color.RED))


def input_float(prompt, min_val=0.0):
    """Validated float input."""
    while True:
        try:
            val = float(input(prompt).strip())
            if val < min_val:
                print(colored(f"⚠ Value must be >= {min_val}", Color.RED))
                continue
            return val
        except ValueError:
            print(colored("⚠ Please enter a valid number.", Color.RED))


def input_str(prompt, allow_empty=False):
    """Validated string input."""
    while True:
        val = input(prompt).strip()
        if val or allow_empty:
            return val
        print(colored("⚠ This field cannot be empty.", Color.RED))


def generate_barcode():
    """Simulate a 12-digit barcode (EAN-like)."""
    return ''.join(random.choices(string.digits, k=12))


def print_table(headers, rows):
    """Pretty-print a table in CLI."""
    if not rows:
        print(colored("No data to display.", Color.YELLOW))
        return

    col_widths = [
        max(len(str(h)), max((len(str(r[i])) for r in rows), default=0))
        for i, h in enumerate(headers)
    ]

    sep = "+".join("-" * (w + 2) for w in col_widths)
    sep = f"+{sep}+"

    print(sep)
    print("| " + " | ".join(f"{h:<{col_widths[i]}}" for i, h in enumerate(headers)) + " |")
    print(sep)
    for row in rows:
        print("| " + " | ".join(f"{str(v):<{col_widths[i]}}" for i, v in enumerate(row)) + " |")
    print(sep)