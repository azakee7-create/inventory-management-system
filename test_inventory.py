import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from inventory import Inventory
from product import Product


class TestInventory(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.filename = Path(self.temp_dir.name) / "test_inventory.json"
        self.inventory = Inventory(self.filename)

        self.laptop = Product(
            "P001", "Laptop", "Electronics", 799.99, 3
        )

        self.mouse = Product(
            "P002", "Mouse", "Accessories", 25.00, 10
        )

        self.inventory.add_product(self.laptop)
        self.inventory.add_product(self.mouse)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_product(self):
        self.assertEqual(len(self.inventory.list_products()), 2)

    def test_duplicate_product(self):
        with self.assertRaises(ValueError):
            self.inventory.add_product(self.laptop)

    def test_get_product(self):
        product = self.inventory.get_product("P001")
        self.assertEqual(product.name, "Laptop")

    def test_remove_product(self):
        self.inventory.remove_product("P001")
        self.assertIsNone(self.inventory.get_product("P001"))

    def test_update_product(self):
        self.inventory.update_product("P001", quantity=20)
        self.assertEqual(
            self.inventory.get_product("P001").quantity, 20
        )

    def test_search_products(self):
        results = self.inventory.search_products("laptop")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].product_id, "P001")

    def test_case_insensitive_search(self):
        results = self.inventory.search_products("LAPTOP")
        self.assertEqual(len(results), 1)

    def test_sort_products(self):
        results = self.inventory.sort_products("price")
        self.assertEqual(results[0].name, "Mouse")

    def test_low_stock(self):
        results = self.inventory.low_stock_products()
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].name, "Laptop")

    def test_total_inventory_value(self):
        self.assertAlmostEqual(
            self.inventory.total_inventory_value(), 2649.97
        )

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            Product("P003", "Keyboard", "Accessories", -10, 5)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            Product("P003", "Keyboard", "Accessories", 50, -5)

    def test_data_persistence(self):
        reloaded = Inventory(self.filename)
        self.assertEqual(len(reloaded.list_products()), 2)
        self.assertEqual(
            reloaded.get_product("P001").name, "Laptop"
        )

    def test_remove_nonexistent_product(self):
        with self.assertRaises(ValueError):
            self.inventory.remove_product("P999")

    def test_invalid_sort_field(self):
        with self.assertRaises(ValueError):
            self.inventory.sort_products("invalid")


if __name__ == "__main__":
    unittest.main()
