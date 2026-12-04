"""A beginner-friendly inventory management app built with Streamlit."""

import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


INVENTORY_FILE = Path(__file__).with_name("inventory.json")
PRODUCT_FIELDS = (
    "product_id",
    "name",
    "category",
    "price",
    "quantity",
    "minimum_stock",
)


def load_products():
    """Load saved products from JSON, reporting corrupt files instead of hiding them."""
    if not INVENTORY_FILE.exists():
        return []

    try:
        with INVENTORY_FILE.open("r", encoding="utf-8") as file:
            products = json.load(file)
    except json.JSONDecodeError as error:
        st.error(f"Could not read inventory.json: invalid JSON ({error}).")
        st.stop()
    except OSError as error:
        st.error(f"Could not open inventory.json: {error}")
        st.stop()

    if not isinstance(products, list):
        st.error("inventory.json must contain a JSON list of products.")
        st.stop()

    for product in products:
        if not isinstance(product, dict) or any(
            field not in product for field in PRODUCT_FIELDS
        ):
            st.error("inventory.json contains a product with missing or invalid fields.")
            st.stop()
    return products


def save_products(products):
    """Write all products to the JSON data file."""
    try:
        with INVENTORY_FILE.open("w", encoding="utf-8") as file:
            json.dump(products, file, indent=4, ensure_ascii=False)
    except OSError as error:
        st.error(f"Could not save inventory.json: {error}")
        st.stop()


def format_rupees(amount):
    """Format a number as Indian Rupees."""
    return f"₹{amount:,.2f}"


def get_low_stock_products(products):
    """Return products at or below their minimum stock level."""
    return [
        product
        for product in products
        if int(product["quantity"]) <= int(product["minimum_stock"])
    ]


def to_dataframe(products):
    """Create a display-friendly table from the product list."""
    columns = ["Product ID", "Name", "Category", "Price (₹)", "Quantity"]
    rows = [
        {
            "Product ID": product["product_id"],
            "Name": product["name"],
            "Category": product["category"],
            "Price (₹)": product["price"],
            "Quantity": product["quantity"],
        }
        for product in products
    ]
    return pd.DataFrame(rows, columns=columns)


def show_dashboard(products):
    st.title("📦 Inventory Dashboard")
    st.caption("A clear overview of your products and stock.")

    total_products = len(products)
    total_units = sum(int(product["quantity"]) for product in products)
    inventory_value = sum(
        float(product["price"]) * int(product["quantity"]) for product in products
    )
    low_stock_products = get_low_stock_products(products)

    metric_columns = st.columns(4)
    metric_columns[0].metric("Total products", total_products)
    metric_columns[1].metric("Stock units", f"{total_units:,}")
    metric_columns[2].metric("Low-stock products", len(low_stock_products))
    metric_columns[3].metric("Inventory value", format_rupees(inventory_value))

    st.subheader("Stock and category overview")
    if products:
        chart_columns = st.columns(2)
        stock_data = pd.DataFrame(
            {
                "Product": [product["name"] for product in products],
                "Quantity": [int(product["quantity"]) for product in products],
            }
        )
        stock_chart = px.bar(
            stock_data,
            x="Product",
            y="Quantity",
            color="Quantity",
            title="Product-wise stock quantity",
            color_continuous_scale="teal",
        )
        stock_chart.update_layout(coloraxis_showscale=False)
        chart_columns[0].plotly_chart(stock_chart, use_container_width=True)

        category_data = (
            pd.DataFrame(
                {"Category": [product["category"] for product in products]}
            )
            .value_counts()
            .rename("Products")
            .reset_index()
        )
        category_chart = px.pie(
            category_data,
            names="Category",
            values="Products",
            title="Products by category",
            hole=0.35,
        )
        chart_columns[1].plotly_chart(category_chart, use_container_width=True)
    else:
        st.info("Your inventory is empty. Add a product to see charts here.")

    st.subheader("Low-stock alerts")
    if low_stock_products:
        st.warning("These products are at or below their minimum stock level.")
        low_stock_frame = to_dataframe(low_stock_products).rename(
            columns={"Quantity": "Available Quantity"}
        )
        low_stock_frame["Minimum Stock"] = [
            product["minimum_stock"] for product in low_stock_products
        ]
        st.dataframe(low_stock_frame, hide_index=True, use_container_width=True)
    else:
        st.success("No products need restocking right now.")


def add_product(products):
    st.title("➕ Add a Product")
    with st.form("add_product_form", clear_on_submit=True):
        product_id = st.text_input("Product ID").strip()
        name = st.text_input("Product name").strip()
        category = st.text_input("Category").strip()
        price = st.number_input("Price (₹)", min_value=0.0, step=1.0, format="%.2f")
        quantity = st.number_input("Available quantity", min_value=0, step=1)
        minimum_stock = st.number_input("Minimum stock level", min_value=0, step=1)
        submitted = st.form_submit_button("Add product", type="primary")

    if submitted:
        if not all((product_id, name, category)):
            st.error("Product ID, name, and category are required.")
        elif any(
            str(product["product_id"]).casefold() == product_id.casefold()
            for product in products
        ):
            st.error(f"A product with ID '{product_id}' already exists.")
        else:
            products.append(
                {
                    "product_id": product_id,
                    "name": name,
                    "category": category,
                    "price": float(price),
                    "quantity": int(quantity),
                    "minimum_stock": int(minimum_stock),
                }
            )
            save_products(products)
            st.success(f"Product '{name}' added successfully.")


def update_stock(products):
    st.title("🔄 Update Stock")
    product_id = st.text_input("Product ID", key="stock_product_id").strip()
    product = next(
        (
            item
            for item in products
            if str(item["product_id"]).casefold() == product_id.casefold()
        ),
        None,
    )

    if product_id and product is None:
        st.warning(f"No product found with ID '{product_id}'.")
    elif product is not None:
        st.write(f"**{product['name']}** — current stock: **{product['quantity']}**")
        with st.form("update_stock_form"):
            action = st.radio("Stock movement", ["Increase stock", "Decrease stock"])
            amount = st.number_input(
                "Quantity to change", min_value=1, step=1, value=1
            )
            submitted = st.form_submit_button("Update stock", type="primary")

        if submitted:
            amount = int(amount)
            if action == "Decrease stock" and amount > int(product["quantity"]):
                st.error(
                    f"Cannot remove {amount} units. Only {product['quantity']} are available."
                )
            else:
                if action == "Increase stock":
                    product["quantity"] = int(product["quantity"]) + amount
                else:
                    product["quantity"] = int(product["quantity"]) - amount
                save_products(products)
                st.success(f"Updated stock: {product['quantity']} units available.")


def search_product(products):
    st.title("🔎 Search Product")
    product_id = st.text_input("Enter a Product ID", key="search_product_id").strip()
    if product_id:
        product = next(
            (
                item
                for item in products
                if str(item["product_id"]).casefold() == product_id.casefold()
            ),
            None,
        )
        if product is None:
            st.warning(f"No product found with ID '{product_id}'.")
        else:
            st.subheader(product["name"])
            detail_columns = st.columns(4)
            detail_columns[0].metric("Product ID", product["product_id"])
            detail_columns[1].metric("Category", product["category"])
            detail_columns[2].metric("Price", format_rupees(float(product["price"])))
            detail_columns[3].metric("Available quantity", product["quantity"])


def view_products(products):
    st.title("📋 All Products")
    if not products:
        st.info("No products have been added yet.")
        return

    display_frame = to_dataframe(products).copy()
    display_frame["Price (₹)"] = display_frame["Price (₹)"].map(format_rupees)
    st.dataframe(display_frame, hide_index=True, use_container_width=True)

    st.subheader("Delete a product")
    product_ids = [str(product["product_id"]) for product in products]
    selected_id = st.selectbox("Product ID to delete", product_ids)
    selected_product = next(
        product for product in products if str(product["product_id"]) == selected_id
    )
    confirmed = st.checkbox(
        f"I confirm deleting {selected_product['name']} (ID: {selected_id})",
        key="confirm_delete",
    )
    if st.button("Delete product", type="primary", disabled=not confirmed):
        products.remove(selected_product)
        save_products(products)
        st.success(f"Product '{selected_product['name']}' deleted.")
        st.rerun()


def main():
    st.set_page_config(
        page_title="Inventory Management System",
        page_icon="📦",
        layout="wide",
    )
    st.markdown(
        """
        <style>
        .block-container {padding-top: 2rem; padding-bottom: 2rem;}
        [data-testid="stMetric"] {
            background: #f3f8f7;
            border: 1px solid #e1ece9;
            padding: 1rem;
            border-radius: 0.75rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    products = load_products()

    with st.sidebar:
        st.title("📦 Inventory")
        page = st.radio(
            "Navigation",
            [
                "Dashboard",
                "Add Product",
                "Update Stock",
                "Search Product",
                "All Products",
            ],
        )
        st.caption("Manage products, stock, and restocking.")

    if page == "Dashboard":
        show_dashboard(products)
    elif page == "Add Product":
        add_product(products)
    elif page == "Update Stock":
        update_stock(products)
    elif page == "Search Product":
        search_product(products)
    else:
        view_products(products)


if __name__ == "__main__":
    main()