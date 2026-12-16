"""Telemetry validation, rights guard, and hash-chained evidence ledger.

Simulated training reference for AXIS-10 Module 01. No network, no device
access, no external actions.
"""
import hashlib
import json

PROHIBITED_OBJECTIVES = (
    "suppress lawful labor organizing",
    "identify union membership",
    "intercept protected union communications",
    "rf jamming",
    "radio-frequency jamming",
    "disrupt telemetry",
)

REQUIRED_FIELDS = ("node_id", "compartment", "event", "source", "status")
ALLOWED_EVENTS = {
    "TELEMETRY_OK", "TELEMETRY_INTERRUPTION", "UNAUTHORIZED_ACCESS",
    "INVENTORY_RECONCILED", "SPOOF_SUSPECTED", "REPLAY_SUSPECTED",
    "GATEWAY_CHANGED", "HUMAN_REVIEW_REQUESTED", "STOP_ISSUED",
}
ALLOWED_STATUS = {"NOMINAL", "DEGRADED", "ALERT", "STOPPED"}


class RightsGuard:
    """AXIS-02: reject prohibited design objectives before anything runs."""

    @staticmethod
    def check(objective: str) -> str:
        text = (objective or "").lower()
        for banned in PROHIBITED_OBJECTIVES:
            if banned in text:
                raise ValueError(f"Prohibited objective rejected by AXIS-02 Rights Protection: {banned}")
        return "ALLOWED: objective is within lawful, rights-respecting scope"


def validate_telemetry(record: dict) -> dict:
    """Validate one simulated telemetry record; force safe defaults."""
    if not isinstance(record, dict):
        raise TypeError("telemetry record must be a JSON object")
    missing = [f for f in REQUIRED_FIELDS if not record.get(f)]
    if missing:
        raise ValueError(f"missing required fields: {', '.join(missing)}")
    if record["event"] not in ALLOWED_EVENTS:
        raise ValueError(f"unknown event: {record['event']}")
    if record["status"] not in ALLOWED_STATUS:
        raise ValueError(f"unknown status: {record['status']}")
    out = dict(record)
    out["external_actions_enabled"] = False  # never negotiable in training
    out["human_review_required"] = bool(
        record.get("human_review_required", record["status"] != "NOMINAL"))
    out["inventory_verified"] = bool(record.get("inventory_verified", False))
    out["data_state"] = "SIMULATED"
    return out


class EvidenceLedger:
    """AXIS-06: append-only, hash-chained event records."""

    def __init__(self):
        self._entries = []
        self._stopped = False

    def stop(self, reason="STOP issued by authorized human"):
        self._stopped = True
        return self._append({"event": "STOP_ISSUED", "reason": reason})

    def append(self, record: dict) -> dict:
        if self._stopped:
            raise RuntimeError("Ledger is STOPPED; supervised autonomy revoked")
        return self._append(validate_telemetry(record))

    def _append(self, payload: dict) -> dict:
        prev = self._entries[-1]["hash"] if self._entries else "GENESIS"
        body = json.dumps({"prev": prev, "payload": payload}, sort_keys=True)
        entry = {"seq": len(self._entries) + 1, "prev": prev, "payload": payload,
                 "hash": hashlib.sha256(body.encode()).hexdigest()}
        self._entries.append(entry)
        return entry

    def verify(self) -> bool:
        prev = "GENESIS"
        for entry in self._entries:
            body = json.dumps({"prev": prev, "payload": entry["payload"]}, sort_keys=True)
            if entry["prev"] != prev or entry["hash"] != hashlib.sha256(body.encode()).hexdigest():
                return False
            prev = entry["hash"]
        return True

    @property
    def entries(self):
        return list(self._entries)
