from inventory import Inventory
from product import Product


def display_products(products):
    if not products:
        print("\nNo products found.")
        return

    print()
    print(f"{'ID':<10} {'Name':<22} {'Category':<18} "
          f"{'Price':>10} {'Quantity':>10} {'Status':>12}")
    print("-" * 87)

    for product in products:
        status = "LOW STOCK" if product.is_low_stock() else "IN STOCK"

        print(
            f"{product.product_id:<10} "
            f"{product.name:<22} "
            f"{product.category:<18} "
            f"${product.price:>9.2f} "
            f"{product.quantity:>10} "
            f"{status:>12}"
        )


def add_product(inventory):
    print("\n--- Add Product ---")

    product = Product(
        product_id=input("Product ID: ").strip(),
        name=input("Product name: ").strip(),
        category=input("Category: ").strip(),
        price=float(input("Price: $")),
        quantity=int(input("Quantity: ")),
        low_stock_threshold=int(input("Low-stock threshold [5]: ") or 5)
    )

    inventory.add_product(product)
    print("Product added successfully.")


def update_product(inventory):
    print("\n--- Update Product ---")

    product_id = input("Product ID: ").strip()
    product = inventory.get_product(product_id)

    if product is None:
        print("Product not found.")
        return

    print("Press Enter to keep the current value.")

    name = input(f"Name [{product.name}]: ").strip()
    category = input(f"Category [{product.category}]: ").strip()
    price = input(f"Price [{product.price}]: ").strip()
    quantity = input(f"Quantity [{product.quantity}]: ").strip()
    threshold = input(
        f"Low-stock threshold [{product.low_stock_threshold}]: "
    ).strip()

    inventory.update_product(
        product_id,
        name=name or product.name,
        category=category or product.category,
        price=float(price) if price else product.price,
        quantity=int(quantity) if quantity else product.quantity,
        low_stock_threshold=int(threshold)
        if threshold else product.low_stock_threshold
    )

    print("Product updated successfully.")


def remove_product(inventory):
    print("\n--- Remove Product ---")

    product_id = input("Product ID: ").strip()
    product = inventory.get_product(product_id)

    if product is None:
        print("Product not found.")
        return

    confirm = input(f"Remove {product.name}? (y/n): ").lower()

    if confirm == "y":
        inventory.remove_product(product_id)
        print("Product removed successfully.")
    else:
        print("Removal cancelled.")


def search_products(inventory):
    query = input("\nSearch by name, ID or category: ")
    display_products(inventory.search_products(query))


def sort_products(inventory):
    print("\nSort by: name, price, quantity, category")

    field = input("Sorting field: ").lower().strip()
    reverse = input("Descending order? (y/n): ").lower() == "y"

    display_products(inventory.sort_products(field, reverse))


def inventory_summary(inventory):
    products = inventory.list_products()

    print("\n--- Inventory Summary ---")
    print(f"Unique products: {len(products)}")
    print(f"Total units: {sum(p.quantity for p in products)}")
    print(f"Low-stock products: {len(inventory.low_stock_products())}")
    print(f"Total inventory value: ${inventory.total_inventory_value():,.2f}")


def main():
    inventory = Inventory()

    actions = {
        "1": lambda: display_products(inventory.list_products()),
        "2": lambda: add_product(inventory),
        "3": lambda: update_product(inventory),
        "4": lambda: remove_product(inventory),
        "5": lambda: search_products(inventory),
        "6": lambda: sort_products(inventory),
        "7": lambda: display_products(inventory.low_stock_products()),
        "8": lambda: inventory_summary(inventory)
    }

    while True:
        print("\n" + "=" * 42)
        print("       INVENTORY MANAGEMENT SYSTEM")
        print("=" * 42)
        print("1. View all products")
        print("2. Add product")
        print("3. Update product")
        print("4. Remove product")
        print("5. Search products")
        print("6. Sort products")
        print("7. View low-stock products")
        print("8. Inventory summary")
        print("9. Exit")
        print("=" * 42)

        choice = input("Select an option: ").strip()

        if choice == "9":
            print("Inventory saved. Goodbye!")
            break

        action = actions.get(choice)

        if action is None:
            print("Invalid option. Please try again.")
            continue

        try:
            action()
        except (ValueError, TypeError, OSError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
