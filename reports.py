# reports.py
"""Report generation & analytics (with matplotlib graphs)."""

import os
from datetime import datetime
from database import get_connection
from utils import print_table, colored
from config import Color, CURRENCY, REPORTS_DIR, LOW_STOCK_THRESHOLD

os.makedirs(REPORTS_DIR, exist_ok=True)


def total_inventory_value():
    conn = get_connection()
    total = conn.execute(
        "SELECT COALESCE(SUM(price * quantity), 0) FROM products"
    ).fetchone()[0]
    conn.close()
    print(colored(f"\n💰 Total Inventory Value: {CURRENCY}{total:,.2f}", Color.CYAN + Color.BOLD))
    return total


def best_selling_products(limit=5):
    conn = get_connection()
    rows = conn.execute("""
        SELECT p.name, SUM(s.quantity_sold) AS total_sold, SUM(s.total_price) AS revenue
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        GROUP BY p.product_id
        ORDER BY total_sold DESC
        LIMIT ?
    """, (limit,)).fetchall()
    conn.close()
    print(colored("\n🏆 Best-Selling Products:", Color.MAGENTA + Color.BOLD))
    print_table(["Product", "Units Sold", "Revenue"], rows)
    return rows


def sales_summary():
    conn = get_connection()
    summary = conn.execute("""
        SELECT COUNT(*), COALESCE(SUM(quantity_sold), 0), COALESCE(SUM(total_price), 0)
        FROM sales
    """).fetchone()
    conn.close()
    print(colored("\n📊 Sales Summary:", Color.BLUE + Color.BOLD))
    print(f"  Total Transactions : {summary[0]}")
    print(f"  Total Units Sold   : {summary[1]}")
    print(f"  Total Revenue      : {CURRENCY}{summary[2]:,.2f}")
    return summary


def export_full_report():
    """Save a full TXT report."""
    filename = os.path.join(
        REPORTS_DIR,
        f"inventory_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    )

    conn = get_connection()
    products = conn.execute("""
        SELECT product_id, name, category, price, quantity, barcode
        FROM products ORDER BY product_id
    """).fetchall()
    low_stock = conn.execute(
        "SELECT name, quantity FROM products WHERE quantity <= ?",
        (LOW_STOCK_THRESHOLD,)
    ).fetchall()
    total_val = conn.execute(
        "SELECT COALESCE(SUM(price * quantity), 0) FROM products"
    ).fetchone()[0]
    best_sellers = conn.execute("""
        SELECT p.name, SUM(s.quantity_sold), SUM(s.total_price)
        FROM sales s JOIN products p ON s.product_id = p.product_id
        GROUP BY p.product_id ORDER BY SUM(s.quantity_sold) DESC LIMIT 5
    """).fetchall()
    sales = conn.execute("""
        SELECT COUNT(*), COALESCE(SUM(quantity_sold),0), COALESCE(SUM(total_price),0) FROM sales
    """).fetchone()
    conn.close()

    with open(filename, "w", encoding="utf-8") as f:
        f.write("=" * 70 + "\n")
        f.write("        INVENTORY MANAGEMENT SYSTEM - FULL REPORT\n")
        f.write(f"        Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 70 + "\n\n")

        f.write(">> CURRENT INVENTORY\n")
        f.write("-" * 70 + "\n")
        for p in products:
            f.write(f"  [{p[0]}] {p[1]:<25} | {p[2]:<15} | "
                    f"{CURRENCY}{p[3]:>8.2f} | Qty: {p[4]:>4} | BC: {p[5]}\n")

        f.write(f"\n>> TOTAL INVENTORY VALUE: {CURRENCY}{total_val:,.2f}\n\n")

        f.write(">> LOW STOCK ALERTS (<= {} units)\n".format(LOW_STOCK_THRESHOLD))
        f.write("-" * 70 + "\n")
        if low_stock:
            for ls in low_stock:
                f.write(f"  ⚠ {ls[0]} - Only {ls[1]} left!\n")
        else:
            f.write("  ✓ No low-stock items.\n")

        f.write("\n>> BEST-SELLING PRODUCTS\n")
        f.write("-" * 70 + "\n")
        for b in best_sellers:
            f.write(f"  {b[0]:<25} | Sold: {b[1]:>5} | Revenue: {CURRENCY}{b[2]:,.2f}\n")

        f.write("\n>> SALES SUMMARY\n")
        f.write("-" * 70 + "\n")
        f.write(f"  Transactions : {sales[0]}\n")
        f.write(f"  Units Sold   : {sales[1]}\n")
        f.write(f"  Total Revenue: {CURRENCY}{sales[2]:,.2f}\n")

        f.write("\n" + "=" * 70 + "\n")
        f.write("                    END OF REPORT\n")
        f.write("=" * 70 + "\n")

    print(colored(f"✅ Report saved: {filename}", Color.GREEN))


def plot_sales_graph():
    """Bar chart of best-selling products."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print(colored("⚠ matplotlib not installed. Run: pip install matplotlib", Color.RED))
        return

    conn = get_connection()
    rows = conn.execute("""
        SELECT p.name, SUM(s.quantity_sold)
        FROM sales s JOIN products p ON s.product_id = p.product_id
        GROUP BY p.product_id ORDER BY SUM(s.quantity_sold) DESC LIMIT 10
    """).fetchall()
    conn.close()

    if not rows:
        print(colored("⚠ No sales data to plot.", Color.YELLOW))
        return

    names = [r[0] for r in rows]
    qty = [r[1] for r in rows]

    plt.figure(figsize=(10, 6))
    bars = plt.bar(names, qty, color="steelblue", edgecolor="black")
    plt.title("Top 10 Best-Selling Products", fontsize=14, fontweight="bold")
    plt.xlabel("Product")
    plt.ylabel("Units Sold")
    plt.xticks(rotation=30, ha="right")
    for bar, q in zip(bars, qty):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                 str(q), ha="center", va="bottom", fontweight="bold")
    plt.tight_layout()

    graph_path = os.path.join(REPORTS_DIR, f"sales_graph_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png")
    plt.savefig(graph_path)
    print(colored(f"✅ Graph saved: {graph_path}", Color.GREEN))
    plt.show()


def reports_menu():
    while True:
        print(colored("\n--- Reports & Analytics ---", Color.CYAN))
        print("1. Total Inventory Value")
        print("2. Best-Selling Products")
        print("3. Sales Summary")
        print("4. Low-Stock Alert")
        print("5. Export Full Report (TXT)")
        print("6. Sales Graph (matplotlib)")
        print("0. Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            total_inventory_value()
        elif choice == "2":
            best_selling_products()
        elif choice == "3":
            sales_summary()
        elif choice == "4":
            from product_manager import check_low_stock_alerts
            check_low_stock_alerts()
        elif choice == "5":
            export_full_report()
        elif choice == "6":
            plot_sales_graph()
        elif choice == "0":
            break
        else:
            print(colored("Invalid choice.", Color.RED))