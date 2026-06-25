## 📂 Project Structure

inventory_management_system/
│
├── main.py                  # Entry point (CLI menu)
├── database.py              # Database setup & connection
├── product_manager.py       # Product CRUD operations
├── sales_manager.py         # Sales tracking
├── supplier_manager.py      # Supplier management
├── reports.py               # Reporting & analytics
├── utils.py                 # Validation, helpers, barcode
├── config.py                # Config constants
├── requirements.txt         # Dependencies
├── README.md                # Documentation
└── inventory.db             # SQLite DB (auto-generated)
# 📦 Inventory Management System (Python + SQLite)

An advanced CLI-based Inventory Management System with reporting, sales tracking, supplier management, low-stock alerts, barcode simulation, and graph analytics.

## ✨ Features
- ✅ Product CRUD (Add / Update / Delete / Search)
- ✅ Stock management (add/reduce, purchase history)
- ✅ Sales tracking with auto-inventory update
- ✅ Supplier management module
- ✅ Auto barcode generation (12-digit)
- ✅ Low-stock alerts on startup
- ✅ Reports: Inventory value, Best-sellers, Sales summary
- ✅ Export TXT report
- ✅ Matplotlib bar graph for top sellers
- ✅ Case-insensitive search
- ✅ Robust input validation & exception handling
- ✅ Colored CLI output

## how to run the code

bash

Copy code

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/inventory-management-system.git
cd inventory-management-system

2. (Optional) Create a virtual environment
bash

Copy code
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

3. Install dependencies
bash

Copy code
pip install -r requirements.txt

4. Run the app
bash

Copy code
python main.py

🧪 Usage Flow
Start app → DB auto-initializes
Add suppliers (Menu 8) → Add products (Menu 1)
Sell products (Menu 5) → Auto reduces stock
Generate reports (Menu 9) → TXT + graphs saved in reports/
📊 Sample Report
Saved in reports/inventory_report_YYYYMMDD_HHMMSS.txt

📝 License
MIT

yaml

Copy code

---

## ▶️ How to Run (Step-by-step)

1. **Create the folder** `inventory_management_system/` and put all the files above inside it.
2. **Open terminal** in that folder.
3. **Install dependencies**:
   ```bash
   pip install matplotlib

Run:
bash

Copy code
python main.py

The database inventory.db will be auto-created on first run.
Recommended first steps:
Menu 8 → Add a few suppliers
Menu 1 → Add products
Menu 5 → Sell some products
Menu 9 → 5 → Export full TXT report
Menu 9 → 6 → View sales bar chart