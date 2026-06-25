# sales_manager.py
"""Sales transactions & history."""

from database import get_connection
from utils import input_int, print_table, colored
from config import Color, CURRENCY


def sell_product():
    conn = get_connection()
    products = conn.execute(
        "SELECT product_id, name, price, quantity FROM products WHERE quantity > 0"
    ).fetchall()
    if not products:
        print(colored("⚠ No products available for sale.", Color.YELLOW))
        conn.close()
        return

    print_table(["ID", "Name", "Price", "Stock"], products)
    pid = input_int("Enter Product ID to sell: ", min_val=1)

    row = conn.execute(
        "SELECT name, price, quantity FROM products WHERE product_id=?", (pid,)
    ).fetchone()
    if not row:
        print(colored("⚠ Product not found.", Color.RED))
        conn.close()
        return

    name, price, stock = row
    qty = input_int(f"Quantity to sell (available {stock}): ", min_val=1, max_val=stock)

    total = price * qty
    conn.execute(
        "INSERT INTO sales (product_id, quantity_sold, total_price) VALUES (?, ?, ?)",
        (pid, qty, total)
    )
    conn.execute(
        "UPDATE products SET quantity = quantity - ? WHERE product_id=?", (qty, pid)
    )
    conn.commit()
    conn.close()
    print(colored(
        f"✅ Sold {qty} x {name} | Total: {CURRENCY}{total:.2f}",
        Color.GREEN
    ))


def view_sales_history():
    conn = get_connection()
    rows = conn.execute("""
        SELECT s.sale_id, p.name, s.quantity_sold, s.total_price, s.sale_date
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        ORDER BY s.sale_date DESC
        LIMIT 50
    """).fetchall()
    conn.close()
    print_table(["Sale ID", "Product", "Qty", "Total", "Date"], rows)