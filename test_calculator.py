import unittest
from calculator import VoyageInput, calculate_laytime, calculate_tce


class TestDryBulkCalc(unittest.TestCase):
    def test_tce_calculation(self):
        voyage = VoyageInput(
            cargo_qty_mt=50000,
            freight_rate_usd=25.0,
            sea_days=20,
            port_days=5,
            bunker_sea_mt_per_day=28,
            bunker_price_sea_usd=600,
            bunker_port_mt_per_day=4,
            bunker_price_port_usd=800,
            port_disbursements_usd=65000,
            address_comm_pct=2.5,
            brokerage_comm_pct=1.25,
            misc_expenses_usd=5000,
        )
        result = calculate_tce(voyage)
        self.assertEqual(result["net_freight_usd"], 1203125.0)
        self.assertEqual(result["tce_usd_per_day"], 31245.0)

    def test_demurrage_case(self):
        result = calculate_laytime(
            cargo_qty_mt=50000,
            rate_mt_per_day=10000,
            time_used_hours=144,
            demurrage_rate_usd_per_day=15000,
        )
        self.assertEqual(result["status"], "demurrage")
        self.assertEqual(result["amount_usd"], 15000.0)

    def test_despatch_case(self):
        result = calculate_laytime(
            cargo_qty_mt=50000,
            rate_mt_per_day=10000,
            time_used_hours=96,
            demurrage_rate_usd_per_day=15000,
            despatch_ratio=0.5,
        )
        self.assertEqual(result["status"], "despatch")
        self.assertEqual(result["amount_usd"], 7500.0)


if __name__ == "__main__":
    unittest.main()
