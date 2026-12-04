# Security

_Generated from `rules/ruleset.json` by `tools/generate.py`. Edit the rules, not this file._

You choose the posture. It never selects a pattern. It adds controls to whatever the other answers selected, and some combinations raise a conflict. Levels are cumulative.

## `baseline`

Basis: Selected IEC 62443-3-3 foundational requirements; provider-neutral platform controls (for example ISO/IEC 27001 and 27017).

| Tier | Controls |
|---|---|
| Edge | No default or shared passwords; unused services off; signed updates; acquisition flows are read-only; any write flow is limited as in XT-13. |
| Site network | Control devices not reachable from external networks; managed switch access secured; routing sessions authenticated where the protocol supports it. |
| Uplink | Every link, cellular included, ends at or behind a perimeter firewall; outbound only; TLS 1.2 or later or IPsec. |
| Cloud | Encryption in transit and at rest; unique credential per gateway limited to its own data; multi-factor login for people; audit log. |

**One-way and offline sites:** One-way: the diode is the boundary and there is no TLS session across it; protect content with signed batches, encrypted if confidentiality is needed. The onward link from the receive-side node follows the normal uplink and cloud controls. Media: signed, encrypted and scanned.

## `segmented`

Basis: Cumulative on baseline. IEC 62443-3-2 zones and conduits; NIST SP 800-82 guidance for a DMZ.

| Tier | Controls |
|---|---|
| Edge | Certificate identity per gateway; verified boot; encrypted buffer; software inventory; no IP forwarding between field and uplink interfaces. |
| Site network | Zones per cell/area and site level; deny by default between them; every crossing is a declared conduit. |
| Uplink | Links end in a site DMZ. A DMZ relay opens outbound connections; nothing in the DMZ opens connections into control zones; central-to-site content is pulled by the site. |
| Cloud | Least-privilege roles; workload identity per location; managed keys under customer control; data access audit; separated ingest and serving. |

**One-way and offline sites:** One-way: the diode replaces the outbound relay across the boundary and nothing is pulled; artifacts arrive on signed media; certificate lifetime and revocation updates are set by the signed-media update interval. Scheduled links: long-lived certificates and cached revocation lists sized to G_max. Air-gapped media: signed batches with device identity replace online sessions, a controlled transfer station with scanning replaces the DMZ relay, and certificate lifetime and revocation follow the media update interval.

## `zero_trust`

Basis: Cumulative on segmented. NIST SP 800-207; identity starts at the first node able to hold and verify it.

| Tier | Controls |
|---|---|
| Edge | Hardware-protected keys; measured boot with anti-rollback; application allow-listing; each batch signed with device identity, time and a reboot-safe sequence number. |
| Site network | Authenticated admission of devices that support it; gateways stand in for devices that cannot, including fieldbus and deterministic domains; per-flow authorization at conduits; boundaries fail closed while local control keeps running. |
| Uplink | Mutual TLS with per-device certificates, per-flow authorization. |
| Cloud | Per-location keys in hardware-backed key management; separated key and data administration; private access; short-lived credentials; signature and replay checks on ingest; separate signing keys for edge artifacts. |

**One-way and offline sites:** One-way: signed batches replace mutual TLS across the boundary; local certificate authority, policy cache and time source; signed media inbound. Air-gapped media: signed batches with device identity replace mutual TLS; a controlled transfer station with scanning replaces the DMZ relay. Mostly offline: local policy cache, certificate authority or registration, time source. Certificate lifetime is at least renewal age plus the update interval (G_max, or the signed-media interval for one-way and air-gapped rows), and revocation follows that interval.


---

[Home](../README.md) | [Reading plan](reading-plan.md) | Previous: [Cloud](04-cloud.md) | Next: [All combinations](06-all-combinations.md)
