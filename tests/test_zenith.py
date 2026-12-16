import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from axis10_academy.zenith import attribution_confidence

class TestZenith(unittest.TestCase):
    def test_ip_alone_not_identity(self):
        out = attribution_confidence({"host_router": True})
        self.assertFalse(out["identity_proven"])
        self.assertIn("INSUFFICIENT", out["verdict"])
        self.assertFalse(out["external_actions_enabled"])

    def test_four_source_high_but_human_required(self):
        out = attribution_confidence({"host_router": True, "rf_ble": True,
                                      "gps_geospatial": True, "distributed_node": True})
        self.assertEqual(out["confidence"], 1.0)
        self.assertTrue(out["human_review_required"])
        self.assertFalse(out["identity_proven"])

if __name__ == "__main__":
    unittest.main()
