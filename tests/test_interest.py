import unittest
from decimal import Decimal

from mathkit.interest import compound_interest, simple_interest


class InterestTests(unittest.TestCase):
    def test_simple_interest(self):
        self.assertEqual(simple_interest(1000, "0.05", 2), Decimal("100.00"))

    def test_compound_interest(self):
        # 1000 @ 5% for 2 years, monthly capitalisation -> 1104.94
        got = compound_interest(1000, "0.05", 2).quantize(Decimal("0.01"))
        self.assertEqual(got, Decimal("1104.94"))


if __name__ == "__main__":
    unittest.main()