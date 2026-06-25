# product_manager.py
"""Product CRUD & stock operations."""

from database import get_connection
from utils import input_str, input_int, input_float, generate_barcode, print_table, colored
from config import Color, LOW_STOCK_THRESHOLD


def add_product():
    name = input_str("Product Name: ")
    category = input_str("Category: ")
    price = input_float("Price: ", min_val=0.0)
    quantity = input_int("Quantity: ", min_val=0)

    # Supplier selection
    conn = get_connection()
    suppliers = conn.execute("SELECT supplier_id, name FROM suppliers").fetchall()
    supplier_id = None
    if suppliers:
        print("\nAvailable Suppliers:")
        for s in suppliers:
            print(f"  {s[0]}. {s[1]}")
        sid_input = input("Supplier ID (Enter to skip): ").strip()
        if sid_input.isdigit():
            supplier_id = int(sid_input)
    else:
        print(colored("⚠ No suppliers found. Add one first if needed.", Color.YELLOW))

    barcode = generate_barcode()

    try:
        conn.execute("""
            INSERT INTO products (name, category, price, quantity, barcode, supplier_id)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, category, price, quantity, barcode, supplier_id))
        conn.commit()
        print(colored(f"✅ Product '{name}' added. Barcode: {barcode}", Color.GREEN))
    except Exception as e:
        print(colored(f"❌ Error: {e}", Color.RED))
    finally:
        conn.close()


def view_inventory():
    conn = get_connection()
    rows = conn.execute("""
        SELECT p.product_id, p.name, p.category, p.price, p.quantity,
               p.barcode, COALESCE(s.name, 'N/A')
        FROM products p
        LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
        ORDER BY p.product_id
    """).fetchall()
    conn.close()
    print_table(
        ["ID", "Name", "Category", "Price", "Qty", "Barcode", "Supplier"],
        rows
    )


def search_product():
    keyword = input_str("Search (name/category/barcode): ").lower()
    conn = get_connection()
    rows = conn.execute("""
        SELECT product_id, name, category, price, quantity, barcode
        FROM products
        WHERE LOWER(name) LIKE ? OR LOWER(category) LIKE ? OR barcode LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")).fetchall()
    conn.close()
    print_table(["ID", "Name", "Category", "Price", "Qty", "Barcode"], rows)


def update_stock():
    view_inventory()
    pid = input_int("Enter Product ID to update: ", min_val=1)
    qty = input_int("Quantity to ADD (use negative to reduce): ", min_val=-10000)

    conn = get_connection()
    row = conn.execute("SELECT quantity, name FROM products WHERE product_id=?", (pid,)).fetchone()
    if not row:
        print(colored("⚠ Product not found.", Color.RED))
        conn.close()
        return
    new_qty = row[0] + qty
    if new_qty < 0:
        print(colored(f"❌ Cannot reduce below 0. Current stock: {row[0]}", Color.RED))
        conn.close()
        return

    conn.execute("UPDATE products SET quantity=? WHERE product_id=?", (new_qty, pid))
    if qty > 0:
        conn.execute("INSERT INTO purchases (product_id, quantity_added) VALUES (?, ?)", (pid, qty))
    conn.commit()
    conn.close()
    print(colored(f"✅ Stock updated for '{row[1]}'. New qty: {new_qty}", Color.GREEN))


def delete_product():
    view_inventory()
    pid = input_int("Enter Product ID to delete: ", min_val=1)
    conn = get_connection()
    cur = conn.execute("DELETE FROM products WHERE product_id=?", (pid,))
    conn.commit()
    conn.close()
    if cur.rowcount:
        print(colored("✅ Product deleted.", Color.GREEN))
    else:
        print(colored("⚠ Product not found.", Color.YELLOW))


def check_low_stock_alerts():
    conn = get_connection()
    rows = conn.execute("""
        SELECT product_id, name, quantity
        FROM products
        WHERE quantity <= ?
        ORDER BY quantity ASC
    """, (LOW_STOCK_THRESHOLD,)).fetchall()
    conn.close()
    if rows:
        print(colored(f"\n🚨 LOW STOCK ALERT (≤ {LOW_STOCK_THRESHOLD} units):", Color.RED + Color.BOLD))
        print_table(["ID", "Name", "Qty"], rows)
    return rows