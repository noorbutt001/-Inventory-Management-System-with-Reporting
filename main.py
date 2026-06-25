# main.py
"""Entry point - CLI Menu System."""

from database import initialize_database
from product_manager import (
    add_product, view_inventory, update_stock,
    delete_product, search_product, check_low_stock_alerts
)
from sales_manager import sell_product, view_sales_history
from supplier_manager import supplier_menu
from reports import reports_menu
from utils import colored
from config import Color


def banner():
    print(colored("=" * 60, Color.CYAN))
    print(colored("   📦  INVENTORY MANAGEMENT SYSTEM  📦", Color.CYAN + Color.BOLD))
    print(colored("=" * 60, Color.CYAN))


def main_menu():
    print(colored("\n========== MAIN MENU ==========", Color.MAGENTA + Color.BOLD))
    print("1. Add Product")
    print("2. View Inventory")
    print("3. Search Product")
    print("4. Update Stock")
    print("5. Sell Product")
    print("6. View Sales History")
    print("7. Delete Product")
    print("8. Supplier Management")
    print("9. Reports & Analytics")
    print("0. Exit")
    print(colored("=" * 32, Color.MAGENTA))


def main():
    initialize_database()
    banner()

    # Auto low-stock alert on startup
    check_low_stock_alerts()

    actions = {
        "1": add_product,
        "2": view_inventory,
        "3": search_product,
        "4": update_stock,
        "5": sell_product,
        "6": view_sales_history,
        "7": delete_product,
        "8": supplier_menu,
        "9": reports_menu,
    }

    while True:
        try:
            main_menu()
            choice = input("Enter choice: ").strip()
            if choice == "0":
                print(colored("👋 Goodbye!", Color.GREEN))
                break
            action = actions.get(choice)
            if action:
                action()
            else:
                print(colored("⚠ Invalid choice. Try again.", Color.RED))
        except KeyboardInterrupt:
            print(colored("\n👋 Exiting...", Color.YELLOW))
            break
        except Exception as e:
            print(colored(f"❌ Unexpected error: {e}", Color.RED))


if __name__ == "__main__":
    main()