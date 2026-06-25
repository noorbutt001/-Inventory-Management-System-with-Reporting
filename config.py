# config.py
"""Configuration constants for the Inventory Management System."""

DB_NAME = "inventory.db"
LOW_STOCK_THRESHOLD = 10
REPORTS_DIR = "reports"
CURRENCY = "₹"

# ANSI Color codes for CLI
class Color:
    RESET = "\033[0m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    BOLD = "\033[1m"