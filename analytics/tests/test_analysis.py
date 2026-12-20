import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import analyze


class AnalyticsTests(unittest.TestCase):
    def test_service_reconciliation(self):
        m=analyze.service_metrics()
        self.assertEqual(sum(m['actual']),64800)
        self.assertEqual(sum(m['plan']),62000)
        self.assertEqual(sum(r[3] for r in m['queues']),1200)
        self.assertAlmostEqual(m['wape'],3200/64800)
        self.assertEqual(m['next_week'],12500)
        self.assertEqual(m['staffing'],[(11500,64),(12500,70),(13500,75)])

    def test_rolling_backtest(self):
        m=analyze.service_metrics()
        self.assertEqual(m['naive'],[10400,11000,11400])
        self.assertEqual(m['trend'],[10700,11400,11900])
        self.assertAlmostEqual(m['trend_wape'],400/34400)

    def test_booking_dashboard(self):
        m=analyze.travel_metrics()
        self.assertEqual((m['clicks'],m['trips'],m['budget']),(13,6,8150))
        self.assertEqual(m['destinations'][0],('Miami',6))
        self.assertEqual(sum(v for _,v in m['destinations']),13)

    def test_invalid_staffing(self):
        with self.assertRaises(ValueError):
            analyze.fte(100,occupancy=0)
        with self.assertRaises(ValueError):
            analyze.fte(-1)


if __name__=='__main__':
    unittest.main()
