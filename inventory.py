import json
from pathlib import Path
from product import Product


class Inventory:
    def __init__(self, filename="inventory.json"):
        self.filename = Path(filename)
        self.products = {}
        self.load()

    def add_product(self, product: Product):
        if product.product_id in self.products:
            raise ValueError("Product ID already exists.")

        self.products[product.product_id] = product
        self.save()

    def remove_product(self, product_id: str):
        if product_id not in self.products:
            raise ValueError("Product not found.")

        del self.products[product_id]
        self.save()

    def get_product(self, product_id: str):
        return self.products.get(product_id)

    def update_product(self, product_id: str, **changes):
        product = self.get_product(product_id)

        if product is None:
            raise ValueError("Product not found.")

        if "product_id" in changes:
            raise ValueError("Product ID cannot be changed.")

        data = product.to_dict()
        data.update(changes)

        self.products[product_id] = Product.from_dict(data)
        self.save()

    def list_products(self):
        return list(self.products.values())

    def search_products(self, query: str):
        query = query.lower().strip()

        return [
            product
            for product in self.products.values()
            if query in product.name.lower()
            or query in product.product_id.lower()
            or query in product.category.lower()
        ]

    def sort_products(self, sort_by="name", reverse=False):
        valid_fields = ["name", "price", "quantity", "category"]

        if sort_by not in valid_fields:
            raise ValueError("Invalid sorting field.")

        return sorted(
            self.products.values(),
            key=lambda product: getattr(product, sort_by),
            reverse=reverse
        )

    def low_stock_products(self):
        return [
            product
            for product in self.products.values()
            if product.is_low_stock()
        ]

    def total_inventory_value(self):
        return round(
            sum(product.total_value()
                for product in self.products.values()),
            2
        )

    def save(self):
        data = [
            product.to_dict()
            for product in self.products.values()
        ]

        with self.filename.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load(self):
        if not self.filename.exists():
            return

        with self.filename.open("r", encoding="utf-8") as file:
            data = json.load(file)

        self.products = {
            item["product_id"]: Product.from_dict(item)
            for item in data
        }
