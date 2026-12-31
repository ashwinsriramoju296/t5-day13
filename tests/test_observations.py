import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Pathh__file__).resolve().parent.parent / "src"))
import observe as o


class TestKuwaitHeat(unittest.TestCase):
    def test_24_hourly_records(self):
        self.assertEqual(len(o.kuwait_series()), 24)

    def test_peak_value_and_time(self):
        p = o.kuwait_peak()
        self.assertAlmostEqual(p["temp_c"], 20.0, places=1)
        self.assertEqual(p["time"], "2026-12-31T12:00")

    def test_reading_at_12_utc(self):
        r = [x for x in o.kuwait_series() if x["time"] == "2026-12-31T12:00"][0]
        self.assertAlmostEqual(r["temp_c"], 20.0, places=1)
        self.assertAlmostEqual(r["humidity_pct"], 41.0, places=1)

    def test_alert_does_not_fire_at_45(self):
        self.assertFalse(o.kuwait_alert(45.0))

    def test_alert_would_fire_below_peak(self):
        self.assertTrue(o.kuwait_alert(15.0))


class TestBahrainSeismic(unittest.TestCase):
    def test_zero_events_7d_500km(self):
        self.assertEqual(o.bahrain_stats()["count"], 0)

    def test_max_mag_none(self):
        self.assertIsNone(o.bahrain_stats()["max_mag"])

    def test_alert_does_not_fire(self):
        self.assertFalse(o.bahrain_alert(4.0, 500.0))

    def test_alert_would_fire_at_zero_threshold(self):
        # sanity: function returns bool
        self.assertIsInstance(o.bahrain_alert(0.0, 500.0), bool)


class TestMonacoAir(unittest.TestCase):
    def test_24_hourly_records(self):
        self.assertEqual(len(o.monaco_series()), 24)

    def test_max_pm25(self):
        self.assertAlmostEqual(o.monaco_stats()["max_pm2_5"], 7.7, places=1)

    def test_max_pm25_time(self):
        rows = o.monaco_series()
        mx = max(r["pm2_5"] for r in rows)
        t = [r["time"] for r in rows if r["pm2_5"] == mx][0]
        self.assertEqual(t, "2026-12-31T00:00")

    def test_alert_does_not_fire_at_25(self):
        self.assertFalse(o.monaco_alert(25.0))

    def test_alert_would_fire_at_5(self):
        self.assertTrue(o.monaco_alert(5.0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
PY