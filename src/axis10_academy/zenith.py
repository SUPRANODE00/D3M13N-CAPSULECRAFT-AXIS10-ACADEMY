"""AXIS-11 ZENITH-AXIS attribution confidence (simulated training).

Rule: an IP address alone is never proof of a person's identity.
Confidence rises only with corroboration across the four authorized
sources: host-router, RF/BLE, GPS/geospatial (consent), distributed nodes.
"""
SOURCES = ("host_router", "rf_ble", "gps_geospatial", "distributed_node")


def attribution_confidence(evidence: dict) -> dict:
    """evidence: {source: bool} for authorized, corroborating observations."""
    present = [s for s in SOURCES if evidence.get(s)]
    score = round(len(present) / len(SOURCES), 2)
    if len(present) <= 1:
        verdict = "INSUFFICIENT — single-source (e.g. IP alone) is not identity"
    elif len(present) == 2:
        verdict = "LOW — corroborate further before any defensive response"
    elif len(present) == 3:
        verdict = "MODERATE — human review required"
    else:
        verdict = "HIGH — four-source corroboration; human authorization still required"
    return {"sources_present": present, "confidence": score, "verdict": verdict,
            "identity_proven": False, "human_review_required": True,
            "external_actions_enabled": False, "data_state": "SIMULATED"}
