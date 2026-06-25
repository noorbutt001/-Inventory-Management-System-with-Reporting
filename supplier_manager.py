# supplier_manager.py
"""Supplier CRUD operations."""

from database import get_connection
from utils import input_str, print_table, colored
from config import Color


def add_supplier():
    name = input_str("Supplier Name: ")
    contact = input_str("Contact Number: ", allow_empty=True)
    email = input_str("Email: ", allow_empty=True)
    address = input_str("Address: ", allow_empty=True)

    try:
        conn = get_connection()
        conn.execute(
            "INSERT INTO suppliers (name, contact, email, address) VALUES (?, ?, ?, ?)",
            (name, contact, email, address)
        )
        conn.commit()
        conn.close()
        print(colored(f"✅ Supplier '{name}' added.", Color.GREEN))
    except Exception as e:
        print(colored(f"❌ Error: {e}", Color.RED))


def list_suppliers():
    conn = get_connection()
    rows = conn.execute(
        "SELECT supplier_id, name, contact, email, address FROM suppliers"
    ).fetchall()
    conn.close()
    print_table(["ID", "Name", "Contact", "Email", "Address"], rows)


def delete_supplier():
    list_suppliers()
    try:
        sid = int(input("Enter Supplier ID to delete: "))
        conn = get_connection()
        cur = conn.execute("DELETE FROM suppliers WHERE supplier_id = ?", (sid,))
        conn.commit()
        conn.close()
        if cur.rowcount:
            print(colored("✅ Supplier deleted.", Color.GREEN))
        else:
            print(colored("⚠ Supplier not found.", Color.YELLOW))
    except ValueError:
        print(colored("⚠ Invalid ID.", Color.RED))


def supplier_menu():
    while True:
        print(colored("\n--- Supplier Management ---", Color.CYAN))
        print("1. Add Supplier")
        print("2. List Suppliers")
        print("3. Delete Supplier")
        print("0. Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            add_supplier()
        elif choice == "2":
            list_suppliers()
        elif choice == "3":
            delete_supplier()
        elif choice == "0":
            break
        else:
            print(colored("Invalid choice.", Color.RED))