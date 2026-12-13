# Development Log

## 1. Problem Definition

Develop an inventory management application that allows users
to maintain product records, monitor stock levels, search
inventory, and calculate total inventory value.

## 2. Requirements

- Add, retrieve, update, and delete products.
- Search and sort inventory records.
- Identify low-stock products.
- Calculate total inventory value.
- Persist inventory data between application sessions.
- Provide a command-line interface.
- Validate application functionality through automated tests.

## 3. Architecture and Design Decisions

The application separates the product data model, inventory
management logic, and command-line interface.

- product.py: Object-oriented product data model.
- inventory.py: Inventory management and persistence.
- main.py: Command-line interface.
- test_inventory.py: Automated unit tests.

A dictionary-based data structure was selected to support
efficient product lookup using unique identifiers.

JSON was selected for persistent storage because it provides
a lightweight, human-readable format without requiring
a separate database server.

The application uses Python's standard library to minimize
external dependencies.

## 4. Implementation Workflow

1. Define application requirements.
2. Implement the product data model.
3. Develop inventory management operations.
4. Implement searching, sorting, and stock calculations.
5. Add JSON persistence.
6. Integrate the command-line interface.
7. Implement and execute automated tests.
8. Document the application.
9. Publish the repository to GitHub.

## 5. AI-Assisted Development

ChatGPT was used to assist with architecture planning,
code generation, testing, troubleshooting, and documentation.

Generated code was implemented locally and evaluated through
incremental execution and automated testing.

## 6. Troubleshooting

### Git Installation and Environment Configuration

Problem:
Git was initially unavailable through the terminal.

Resolution:
Installed Git and configured the system PATH to make
Git commands accessible from the development environment.

### Repository Publication

Configured the remote GitHub repository and successfully
published the application using Git.

## 7. Automated Validation

The application includes 15 automated unit tests.

The test suite validates core inventory operations,
product management, searching, sorting, stock calculations,
and persistent storage.

Tests can be executed using:

    python -m unittest test_inventory -v

## 8. Continuous Integration

GitHub Actions is configured to automatically validate
the application on pushes and pull requests targeting main.

The workflow performs:

- Repository checkout.
- Python environment configuration.
- Python syntax validation.
- Automated unit testing.

An Ubuntu runner provides cross-platform validation outside
the local Windows development environment.

## 9. Known Limitations

- Command-line interface only.
- Local JSON-based storage.
- Designed for single-user operation.
- No authentication or authorization.
- No concurrent inventory management.

## 10. Potential Improvements

- Relational database integration.
- Graphical user interface.
- REST API integration.
- Multi-user inventory management.
- Transaction history and audit logging.
