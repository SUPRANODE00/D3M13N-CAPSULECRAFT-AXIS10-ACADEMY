"""Run: python3 -m axis10_academy.demo  (simulated, no external actions)"""
import json
from .core import EvidenceLedger, RightsGuard

def main():
    print(RightsGuard.check("detect telemetry interference and preserve evidence"))
    ledger = EvidenceLedger()
    for record in [
        {"node_id": "SELF-4179", "compartment": "C-01", "event": "TELEMETRY_OK",
         "source": "BLE_GATEWAY", "status": "NOMINAL", "inventory_verified": True},
        {"node_id": "SELF-4179", "compartment": "C-01", "event": "TELEMETRY_INTERRUPTION",
         "source": "BLE_GATEWAY", "status": "DEGRADED", "inventory_verified": False},
    ]:
        print(json.dumps(ledger.append(record), indent=2))
    print("ledger verify:", ledger.verify(), "| entries:", len(ledger.entries))

if __name__ == "__main__":
    main()
