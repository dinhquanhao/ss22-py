import unittest
from MP import calculate_energy_financials


class TestEnergyFinancials(unittest.TestCase):

    def test_under_discount_threshold(self):
        devices = [
            {"old_index": 0, "new_index": 10000}
        ]
        total, discount, cost = calculate_energy_financials(devices)

        self.assertEqual(total, 10000)
        self.assertEqual(discount, 0)
        self.assertEqual(cost, 30000000)

    def test_exact_discount_threshold(self):
        devices = [
            {"old_index": 0, "new_index": 50000}
        ]
        total, discount, cost = calculate_energy_financials(devices)

        self.assertEqual(total, 50000)
        self.assertEqual(discount, 3)
        self.assertEqual(cost, 145500000)

    def test_above_discount_threshold(self):
        devices = [
            {"old_index": 0, "new_index": 60000}
        ]
        total, discount, cost = calculate_energy_financials(devices)

        self.assertEqual(total, 60000)
        self.assertEqual(discount, 3)
        self.assertEqual(cost, 174600000)


if __name__ == "__main__":
    unittest.main()
