![D3M13N CAPSULECRAFT Law Enforcement Developer Academy — Training Module 01: Mobilization Intelligence, Compartment Security & Telemetry Defense. Mandala Cortex Dual-Node Intelligence, AXIS-01 through AXIS-10. Detect · Verify · Protect · Respond. Lawful rights respected, no unlawful targeting.](assets/axis10-academy-hero.jpg)

# D3M13N 𖤐 CAPSULECRAFT — Law Enforcement Developer Academy

## AXIS-10 · Public Safety & Distributed Systems Defense

**Training Module 01 — Mobilization Intelligence, Compartment Security & Telemetry Defense**

Created and attributed to **Erik Ivan Rivera**, DBA **D3M13N 𖤐 CAPSULECRAFT**, a U.S. citizen and Full Sail University student (`EIRivera@student.fullsail.edu`).

> Professional developer education under the **MANDALA CORTEX / Dual-Node Intelligence** architecture. This is a simulated, browser-only training portal and reference package. It is not a live law-enforcement system, does not connect to agency systems, and `external_actions_enabled` is always `false`.

**Live site (after GitHub Pages is enabled):** https://supranode00.github.io/D3M13N-CAPSULECRAFT-AXIS10-ACADEMY/

## Operational boundaries — non-negotiable

This program must **not** be designed or used to:

- suppress lawful labor organizing or lawful assembly;
- identify union membership or intercept protected union communications;
- perform unauthorized radio-frequency jamming or disrupt telemetry;
- take automatic physical intervention based solely on algorithmic predictions.

Instead it teaches developers to detect independently verifiable threats, unauthorized compartment access, telemetry interference/spoofing/replay, and communication failure — then preserve evidence and route decisions to authorized humans.

## What is inside

| Path | Purpose |
|---|---|
| `index.html` | Interactive simulated training portal: division map, compartment dashboard, telemetry diagnostics, human-authorization console, evidence ledger, sponsor prospectus |
| `docs/curriculum.md` | Full Module 01 curriculum, lessons, exercise, certification standard |
| `docs/authorization-framework.md` | Human authorization, rights protection, STOP/revocation, audit rules |
| `SPONSOR.md` | Sponsor and institutional collaboration prospectus |
| `src/axis10_academy/` | Python reference package: telemetry validation, rights guard, hash-chained evidence ledger |
| `tests/` | Unit tests for the reference package |
| `CITATION.cff` | Machine-readable attribution / citation metadata |

## Divisions

AXIS-01 Mobilization Awareness · AXIS-02 Rights Protection · AXIS-03 Compartment Intelligence · AXIS-04 RF/BLE Defense · AXIS-05 Telemetry Continuity · AXIS-06 Evidence Vault · AXIS-07 Command Authorization · **AXIS-10 Public Safety & Distributed Systems Defense** (integration division)

## Run the reference package

```bash
python3 -m pip install -e .
python3 -m axis10_academy.demo
python3 -m unittest discover -s tests -v
```

Example telemetry record (simulated):

```json
{
  "node_id": "SELF-4179",
  "compartment": "C-01",
  "event": "TELEMETRY_INTERRUPTION",
  "source": "BLE_GATEWAY",
  "status": "DEGRADED",
  "inventory_verified": false,
  "external_actions_enabled": false,
  "human_review_required": true
}
```

## AXIS-11 — ZENITH-AXIS Origin Intelligence & Router Attribution

New division: four-source discovery (host-router APIs, RF/BLE scanning, consent-based GPS/geospatial mapping, distributed node discovery) integrated into one origin-illumination architecture — authorized infrastructure only, human-supervised defensive response, and **an IP address alone is never proof of a person's identity**. Full module: [docs/axis-11-zenith-axis.md](docs/axis-11-zenith-axis.md); confidence model in `src/axis10_academy/zenith.py`; simulated console on the portal.


## Texas DPS private-security citation

Texas Department of Public Safety, Regulatory Services Division, Private
Security Licensing — bounty hunter information:
https://www.dps.texas.gov/section/private-security/bounty-hunter-information
and Rule §35.121, Investigations Company License, in the Private Security
statutes and rules (2024):
https://www.dps.texas.gov/sites/default/files/documents/rsd/psb/docs/psStatutesAndRules2024.pdf

Cited for educational reference in this simulated training module only.
No operational activity, impersonation, unauthorized apprehension, or
unlicensed private-investigator function is performed or enabled.
external_actions_enabled=false; human review required.

## Sponsor & recognition

Sponsors and institutional collaborators are invited to support open, rights-respecting public-safety developer education. See [SPONSOR.md](SPONSOR.md) and open a GitHub issue using the sponsor template. Recognition is attributed to Erik Ivan Rivera, DBA D3M13N 𖤐 CAPSULECRAFT. No sponsor endorsement is claimed unless a sponsor confirms it in writing.

## License

MIT — see [LICENSE](LICENSE). Attribution to Erik Ivan Rivera / D3M13N 𖤐 CAPSULECRAFT must be retained in copies.
