import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from axis10_academy import EvidenceLedger, RightsGuard, validate_telemetry

BASE = {"node_id": "SELF-4179", "compartment": "C-01",
        "event": "TELEMETRY_INTERRUPTION", "source": "BLE_GATEWAY", "status": "DEGRADED"}

class TestAxis10(unittest.TestCase):
    def test_external_actions_forced_off(self):
        out = validate_telemetry({**BASE, "external_actions_enabled": True})
        self.assertFalse(out["external_actions_enabled"])
        self.assertTrue(out["human_review_required"])
        self.assertEqual(out["data_state"], "SIMULATED")

    def test_missing_field_rejected(self):
        with self.assertRaises(ValueError):
            validate_telemetry({"node_id": "SELF-4179"})

    def test_rights_guard_rejects_prohibited(self):
        for bad in ["suppress lawful labor organizing", "plan RF jamming"]:
            with self.assertRaises(ValueError):
                RightsGuard.check(bad)
        self.assertIn("ALLOWED", RightsGuard.check("detect spoofing, preserve evidence"))

    def test_ledger_chain_and_stop(self):
        ledger = EvidenceLedger()
        ledger.append(BASE)
        ledger.append({**BASE, "event": "TELEMETRY_OK", "status": "NOMINAL"})
        self.assertTrue(ledger.verify())
        ledger.stop()
        with self.assertRaises(RuntimeError):
            ledger.append(BASE)

if __name__ == "__main__":
    unittest.main()
