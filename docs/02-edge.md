# Edge

_Generated from `rules/ruleset.json` by `tools/generate.py`. Edit the rules, not this file._

## Edge patterns

### Thin edge (`thin-edge`)

Acquire read-only, timestamp at source, buffer and forward without loss. No local analytics. ISO 13374 mapping: DA.

**Options:** Lossless compression; persistent store-and-forward.

### Reducing edge (`reducing-edge`)

Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. Settings are recorded as metadata. ISO 13374 mapping: DA, DM.

**Options:** Reduction settings per signal; raw windows around events.

### Local advisory edge (`local-advisory-edge`)

Reducing edge plus on-site detection and advisories for people, working with the uplink down. Never writes to control equipment. ISO 13374 mapping: DA, DM, SD, AG.

**Options:** Deterministic limits (default) or learned model; separate read-only display path.

### Supervisory edge (`supervisory-edge`)

Local advisory edge plus bounded non-safety supervisory requests to the controller. The controller enforces limits, expiry and fallback. Actuation is outside the ISO 13374 blocks.

**Options:** A read-only acquisition flow and one separate write flow limited to the request block; expiring requests; controller-side watchdog; operator override.

## Edge selection rules

Read top to bottom. The first match wins.

| Rule | When | Pattern | Why |
|---|---|---|---|
| EDGE-01 | result_use = local_action | `supervisory-edge` | Automatic requests were explicitly asked for. |
| EDGE-02 | result_use = local_advisory | `local-advisory-edge` | An output must be produced on site during outages. |
| EDGE-03 | data_rate = high | `reducing-edge` | Raw data does not fit the link or is uneconomic to send. |
| EDGE-99 | anything else | `thin-edge` | Results are used off site and raw data fits, so store-and-forward is enough. |


---

[Home](../README.md) | [Reading plan](reading-plan.md) | Previous: [Decision framework](01-decision-framework.md) | Next: [Networking](03-networking.md)
