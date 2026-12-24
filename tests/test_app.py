import unittest
from app import INVENTORY


class AppSmokeTests(unittest.TestCase):
    def test_inventory_is_dict(self):
        self.assertIsInstance(INVENTORY, dict)


if __name__ == "__main__":
    unittest.main()
