# Networking

_Generated from `rules/ruleset.json` by `tools/generate.py`. Edit the rules, not this file._

## Site network patterns

### Single switch or star (`star`)

One switch, or access switches around one central switch. A failure may interrupt collection until repaired; buffering covers only what stays reachable.

**Options:** Redundancy: none by default; RSTP only if a loop is added. Routing: static, one default gateway. Transport: VLANs per ISA-95 level; only IP protocols leave a cell.

### Resilient ring (`resilient-ring`)

A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline.

**Options:** Ring: MRP (IEC 62439-2) or RSTP; PRP or HSR (IEC 62439-3) where an added segment needs zero recovery time. Level boundary: VRRP gateway pair with static routes. Cap each ring at the protocol's and vendor's validated node count (MRP typically 50, plain RSTP much less; confirm against the standard and product data); above that use several redundantly joined rings. State the required recovery time against the on-site deadline. Wireless or mobile: the single-failure requirement applies to infrastructure (wired backbone, access point coverage); a single-attached asset keeps its local advisory on board, or the lack of redundancy (including a single vehicle network) is recorded as an accepted deviation.

### Collapsed core (`collapsed-core`)

Access switches or rings connected to a combined core and distribution layer. The core is a redundant pair when result_use is local or there is an off-site deadline under 15 min (latency moderate or fast); one core is acceptable only for remote insight without such a deadline. When result_use is local_advisory or local_action, or there is an off-site deadline under 15 min (latency moderate or fast), every network element on the path that output needs (access uplinks, cell boundary device, gateway) is dual-homed, ringed or paired. Endpoints not on that path are exempt.

**Options:** Redundancy: link aggregation or multi-chassis pair, VRRP; MRP or RSTP in added access rings. Routing: static or OSPF.

### Spine-leaf (`spine-leaf`)

A routed site-level fabric of at least two spines and multiple leaves. Cell/area networks attach to leaves through their boundary device and are not stretched across the fabric. When result_use is local_advisory or local_action, or there is an off-site deadline under 15 min (latency moderate or fast), every network element on the path that output needs (access uplinks, cell boundary device, leaf attachment of cells and servers, gateway) is dual-homed, ringed or paired. Endpoints not on that path are exempt.

**Options:** Routing: eBGP as described in RFC 7938, or OSPF, with equal-cost multipath. Gateway redundancy: anycast or VRRP. Existing cell networks keep their own redundancy and are not changed. A fabric is justified mainly by heavy server-to-server traffic or many leaves; where traffic is mainly cell-to-server, a routed three-tier design (core, distribution, access) may be used as a recorded deviation.

## Site network selection rules

Read top to bottom. The first match wins.

| Rule | When | Pattern | Why |
|---|---|---|---|
| SN-01 | endpoints = very_large | `spine-leaf` | Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule. |
| SN-02 | endpoints = large | `collapsed-core` | Many access switches or cells need aggregation. |
| SN-03 | result_use = local_advisory or local_action | `resilient-ring` | On-site outputs need the network to survive one failure. |
| SN-04 | latency = moderate or fast | `resilient-ring` | A short off-site deadline is also an availability need: one switch failure must not stop collection. |
| SN-99 | anything else | `star` | Small location with no on-site output and no short off-site deadline. |

## Uplink patterns

### Single uplink, edge-initiated (`single-uplink`)

One link per location, outbound connections only, store-and-forward, to the central platform without a hub. Any required boundary firewall or relay stays in the path.

**Options:** Transport: TLS outbound, or IPsec tunnel. Routing: static default route; an existing enterprise WAN may be reused.

### Diverse dual uplink (`diverse-uplink`)

Two links on different media or carriers with automatic failover and priority for live data.

**Options:** Failover: static routes with path tracking, dynamic multihoming (BGP) or SD-WAN. Transport: TLS or IPsec on each path. Failover time must be shorter than the off-site deadline and is tested. The two links do not share one router, firewall or DMZ relay; if they do, record the single point of failure as an accepted residual risk with a named owner.

### Scheduled or opportunistic sync (`scheduled-sync`)

Resumable, idempotent bulk transfer during connection windows, or on controlled removable media.

**Options:** Transport: TLS or IPsec in windows, or signed and encrypted media. Routing: static while connected.

### One-way transfer (`one-way-transfer`)

A unidirectional gateway terminates protocols on each side and replicates data outward. Nothing returns over the network. A store-and-forward node on the receive side holds data until the central platform acknowledges it.

**Options:** Across the diode: sequence numbers with redundant sending or forward error correction; no routing, tunnel or acknowledgement. Behind it: receive-side buffer of at least r x G_max x 2 and acknowledged TLS or IPsec delivery under the normal uplink controls.

## Uplink selection rules

Read top to bottom. The first match wins.

| Rule | When | Pattern | Why |
|---|---|---|---|
| UP-01 | connectivity = one_way | `one-way-transfer` | No return path exists. |
| UP-02 | connectivity = mostly_offline | `scheduled-sync` | Long gaps are normal and a second link cannot create coverage. |
| UP-03 | latency = moderate or fast AND connectivity = reliable or intermittent | `diverse-uplink` | Normal outages of a single link can exceed an off-site deadline under 15 min. |
| UP-99 | anything else | `single-uplink` | No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11. |


---

[Home](../README.md) | [Reading plan](reading-plan.md) | Previous: [Edge](02-edge.md) | Next: [Cloud](04-cloud.md)
