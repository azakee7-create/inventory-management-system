# Inventory Management System
[![Continuous Integration](https://github.com/azakee7-create/inventory-management-system/actions/workflows/ci.yml/badge.svg)](https://github.com/azakee7-create/inventory-management-system/actions/workflows/ci.yml)
A Python-based command-line application for managing product
inventory, tracking stock levels, and calculating inventory value.

## Features

- Add, update, and remove products
- Track product prices and stock quantities
- Search by product name, ID, or category
- Sort products by name, price, quantity, or category
- Identify low-stock products using configurable thresholds
- Calculate total inventory value
- Persistent data storage using JSON
- Input validation and error handling
- 15 automated unit tests

## Technologies

- Python 3
- Object-oriented programming (OOP)
- JSON data storage
- Python unittest framework
- Git and GitHub

## Project Structure

| File | Description |
| --- | --- |
| main.py | Command-line interface and user interaction |
| product.py | Product data model and validation |
| inventory.py | Inventory operations and data persistence |
| test_inventory.py | Automated unit tests |
| .gitignore | Version control exclusions |

## Installation

Clone the repository:

```bash
git clone https://github.com/azakee7-create/inventory-management-system.git
cd inventory-management-system
```

No external dependencies are required.

## Usage

Run the application:

```bash
python main.py
```

The interactive menu provides the following options:

1. View all products
2. Add product
3. Update product
4. Remove product
5. Search products
6. Sort products
7. View low-stock products
8. Inventory summary
9. Exit

Inventory data is automatically saved to a local JSON file.

## Testing

Run the automated test suite:

```bash
python -m unittest test_inventory -v
```

The test suite contains 15 tests covering product operations,
searching, sorting, input validation, inventory calculations,
and data persistence.

## Technical Implementation

The application uses object-oriented design to separate the
product data model, inventory management logic, and user interface.

Dictionaries provide product lookup by unique ID, while lists
support searching, filtering, and sorting operations.

JSON serialization enables persistent storage between sessions.

## Development Process

The project was developed through the following stages:

1. Requirements definition
2. Application design
3. Feature implementation
4. Manual functionality testing
5. Automated unit testing
6. Documentation and version control

AI-assisted development tools were used during implementation
and testing.

## Author

Aneesah Zakee
