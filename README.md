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


# INVENTORY MANAGEMENT SYSTEM

## 1. Knowledge of Each and Every Line in the Program

Every line of code in the Inventory Management System
should be understood clearly.

The project is developed using Python. Each statement,
variable, function, condition and loop should be
understood before explaining the project.

The main operations include:
- Adding new products.
- Updating product stock.
- Searching products using Product ID.
- Checking low-stock alerts.
- Calculating total inventory value.

The developer should understand:
- What each variable represents.
- Why each function is created.
- How conditional statements work.
- How loops are used.
- How data is stored and retrieved.
- How input and output are processed.

Example:

```python
def add_product():
    product_id = input("Enter Product ID: ")
    product_name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))

    print("Product added successfully")
```

Explanation:
1. `def add_product()` defines a function.
2. `product_id` stores the product ID.
3. `product_name` stores the product name.
4. `quantity` stores the available stock.
5. `print()` displays a success message.

## 2. Low-Level Design (LLD) Document

Low-Level Design explains the internal working
of the project in detail.

It describes individual modules, functions,
variables, inputs, processing and outputs.

### Modules Used

**1. Add Product Module**
- Accepts product ID.
- Accepts product name.
- Accepts product price.
- Accepts product quantity.
- Stores the product details.

**2. Update Stock Module**
- Accepts product ID.
- Checks whether the product exists.
- Updates the available quantity.
- Displays the updated stock.

**3. Search Product Module**
- Accepts product ID.
- Searches for the product.
- Displays product details.
- Displays a message if the product is not found.

**4. Low Stock Alert Module**
- Checks the available product quantity.
- Compares it with the minimum stock level.
- Displays products that need restocking.

**5. Calculate Inventory Value Module**
- Retrieves product prices and quantities.
- Multiplies price by quantity.
- Calculates the total inventory value.
- Displays the final amount.

### Function Design

| Function | Description |
|---|---|
| add_product() | Adds new products |
| update_stock() | Updates product quantity |
| search_product() | Searches products |
| low_stock_alert() | Checks low stock |
| calculate_total_value() | Calculates inventory value |

## 3. High-Level Design (HLD) Document

High-Level Design describes the overall
architecture and structure of the project.

It explains how different components
communicate with each other.

### Project Architecture

User
  |
  v
User Interface
  |
  v
Python Application
  |
  v
Inventory Management Modules
  |
  v
Product Data Storage
  |
  v
Output to User

### Main Components

**1. User Interface**
Allows users to enter product information
and select inventory operations.

**2. Application Logic**
Processes user requests and performs
inventory-related operations.

**3. Inventory Management Module**
Handles adding, updating, searching
and checking product details.

**4. Data Storage**
Stores product information for future use.

**5. Output**
Displays updated product information,
stock availability and inventory value.

### Technologies Used
- Programming Language: Python
- IDE: Visual Studio Code
- Database: Mention the database actually used.
- Operating System: Windows

## 4. Project Workflow, Functions and File Structure

### Project Workflow

1. Start the application.
2. Display the main menu.
3. Accept the user's choice.
4. Execute the selected operation.
5. Process product information.
6. Store or update product details.
7. Display the result.
8. Return to the main menu.
9. Exit the application when requested.

### Functions Used

**add_product()**
Used to add new products.

**update_stock()**
Used to modify available stock.

**search_product()**
Used to find products using Product ID.

**low_stock_alert()**
Used to identify products with low stock.

**calculate_total_value()**
Used to calculate the total inventory value.

### File Structure

Inventory_Management_System/
│
├── README.md
├── main.py
├── requirements.txt
│
├── documentation/
│   ├── HLD.md
│   └── LLD.md
│
└── project_without_documentation/
    └── main.py

Note: Adjust the structure according to
the actual files in your project.

## 5. Maintain Documentation for Each and Every Line

Documentation should be maintained along with
the source code.

Each important function, variable and operation
should have a proper explanation.

### Documentation Practices

- Add comments to explain important statements.
- Use meaningful variable names.
- Add docstrings to functions.
- Explain the purpose of each module.
- Maintain updated project documentation.
- Update documentation whenever code changes.

Example:

```python
def search_product(product_id):
    """
    Search for a product using its ID.

    Args:
        product_id: Unique product identifier.

    Returns:
        Product details if found.
    """
    pass
```

This helps developers understand the code
and makes future maintenance easier.

## 6. Maintain Two Project Folders

The project should be maintained in two separate
folders.

### Folder 1: Project With Documentation

This folder contains:
- Complete Python source code.
- README.md file.
- HLD documentation.
- LLD documentation.
- Function explanations.
- Project workflow.
- Code comments and explanations.

### Folder 2: Project Without Documentation

This folder contains:
- Python source code.
- Required project files.
- No additional explanatory documentation.

### Purpose

The documented version helps developers
understand the complete project.

The non-documented version provides the
actual project files without additional
documentation.

## 7. Knowledge of Functions and Classes

The developer should know how many functions
and classes are used in the project.

### Functions

Functions are reusable blocks of code
created to perform specific operations.

Examples:
- add_product()
- update_stock()
- search_product()
- low_stock_alert()
- calculate_total_value()

### Classes

Classes are blueprints used to create objects.

For example, a Product class can represent
individual product details.

Example:

```python
class Product:
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
```

### Important Points

- Understand the purpose of each function.
- Understand the attributes of each class.
- Know how functions are called.
- Understand how objects are created.
- Know how different modules interact.

The exact number of functions and classes
should be counted from the final source code.

## 8. Bottlenecks Faced While Creating the Project

Bottlenecks are difficulties or problems
faced during project development.

### Common Challenges

**1. Python Version Compatibility**
Some libraries or features may not work
with certain Python versions.

**2. Input Validation**
Handling incorrect product IDs, negative
quantities and invalid prices.

**3. Product Search**
Finding the correct product using its ID.

**4. Stock Management**
Maintaining accurate stock quantities
while updating product information.

**5. Data Storage**
Ensuring product information is stored
and retrieved correctly.

**6. Error Handling**
Handling invalid inputs and unexpected
errors without stopping the application.

**7. Integration**
Connecting different functions and
modules correctly.

### Solutions

- Use a compatible Python version.
- Apply input validation.
- Use proper conditional statements.
- Handle exceptions.
- Test each function separately.
- Verify data storage and retrieval.

## 9. Alternative Options for Project Workflow and Functions

Alternative options are different ways
to implement the same functionality.

### Alternative Approaches

**1. Product Data Storage**
- Python Dictionary
- JSON File
- CSV File
- SQLite Database

**2. User Interface**
- Command-Line Interface (CLI)
- Tkinter GUI
- Web Application using Flask

**3. Product Search**
- Linear Search
- Dictionary-Based Lookup
- Database Query

**4. Stock Management**
- Separate update function.
- Class-based stock management.
- Database-based stock updates.

**5. Project Structure**
- Single Python File.
- Multiple Python Modules.
- Object-Oriented Programming.

### Benefits of Alternative Approaches

- Improves code organization.
- Makes maintenance easier.
- Provides flexibility.
- Helps improve performance.
- Makes the project scalable.

### Purpose

Handwritten documentation helps developers
understand and explain the project clearly.

It also helps during project reviews,
technical presentations and interviews.

## Conclusion

The Inventory Management System demonstrates
how Python can be used to manage product
information and stock operations.

By maintaining HLD, LLD, source code,
project workflow and proper documentation,
the project becomes easier to understand,
maintain, test and improve.
