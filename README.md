# Inventory Management System

A beginner-friendly inventory dashboard built with Python, Streamlit, Pandas,
Plotly, and JSON. It lets you maintain product details, update stock, find
products, see low-stock alerts, and explore interactive inventory charts.

## Features

- Dashboard cards for product count, total stock units, low-stock count, and
  total inventory value in Indian Rupees.
- Interactive bar chart of product quantities and pie chart of products by
  category.
- Add products with required-field and duplicate-ID validation.
- Increase or decrease stock without allowing a negative quantity.
- Search by Product ID (IDs are matched without regard to letter case).
- View all products and delete a selected product after confirmation.
- Low-stock table for products with quantity less than or equal to their
  minimum stock level.
- Product data is saved to `inventory.json` whenever it changes.

## Project files

- `app.py` — Streamlit application and inventory operations.
- `inventory.json` — persistent product data, pre-filled with sample products.
- `requirements.txt` — required Python packages.

## Setup and run

1. Install Python 3.9 or newer.
2. Open a terminal in the project folder.
3. (Optional) Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Start the dashboard:

   ```powershell
   python -m streamlit run app.py
   ```

Streamlit opens the app in your browser. The sample inventory is available
immediately. Added, updated, and deleted products are written to `inventory.json`
beside `app.py`, so changes remain after restarting the application.

## How to use

1. Choose a page from the sidebar.
2. On **Add Product**, enter the ID, name, category, price, quantity, and
   minimum stock level, then submit.
3. On **Update Stock**, enter a Product ID, choose an increase or decrease, and
   enter the quantity to move.
4. On **Search Product**, enter an ID to see its current details.
5. On **All Products**, review the inventory table or select a product, confirm
   deletion, and delete it.
6. Return to **Dashboard** for current totals, charts, and restocking alerts.

## Data format

`inventory.json` contains a list of products. Each product has a unique
The app validates records when loading the file and reports invalid JSON or
missing fields rather than silently replacing saved data.
