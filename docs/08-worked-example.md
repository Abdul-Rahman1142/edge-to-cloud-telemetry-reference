# Worked example: turbomachinery at a large plant

This is a fictional plant with made-up equipment names and round numbers. It shows one path through the
[decision framework](01-decision-framework.md). It does not describe any real site, product or configuration.

## The situation

A single large plant runs two turbine units and a compressor train. Engineers want vibration, temperature,
pressure and speed data analysed off site, and operators want advisories on site even if the internet link is down.

## The gate

Is any requested function a protection or safety function? Turbine trips and machinery protection exist at
this plant, so yes. Those actions stay in the certified protection system. The digitalization path only
reads their events and states.

## The answers

| Question | Answer | Reason |
|---|---|---|
| `sites` | `one` | One plant, one uplink boundary |
| `endpoints` | `very_large` | About 2,400 wired ports, including planned growth |
| `data_rate` | `high` | Vibration waveforms |
| `latency` | `moderate` | Remote engineers must be alerted within 5 minutes |
| `connectivity` | `reliable` | Wired link, short outages only |
| `result_use` | `local_advisory` | Operators need advisories on site. Nothing writes to controls |
| `cost_ops` | `mature` | Dedicated team with 24/7 on-call |
| `security` | `segmented` | Zones, conduits and a site DMZ |

## The design

| Tier | Pattern | Rule |
|---|---|---|
| Edge | `local-advisory-edge` | EDGE-02 |
| Site network | `spine-leaf` | SN-01 |
| Uplink | `diverse-uplink` | UP-03 |
| Cloud | `streaming-platform` | CLD-01 |

Flavor: `self-managed`. Status: `ok`.

![Spine-leaf telemetry topology](../diagrams/spine-leaf-topology.png)

## Why this shape

- **Edge:** advisories must keep working without the uplink, so detection runs on site. High data rate means
  features and event windows are sent, not every raw sample.
- **Site network:** more than 2,000 ports. Control networks stay in their own cells and join the fabric
  through a boundary device. The fabric is not stretched into them.
- **Uplink:** a single link's outage could exceed the 5 minute deadline, so there are two, with no shared
  firewall or relay.
- **Cloud:** a 5 minute deadline needs processing as data arrives.

This design picks spine-leaf from the port count alone. If traffic were almost entirely cell to server, a routed
three-tier network would be a reasonable recorded deviation.

## Data flow

1. A collector at each cell boundary reads sensors and controllers, read only, and timestamps at the source.
2. It sends over the fabric to the on-site edge pair, which extracts features and raises advisories.
3. The edge forwards live data first, then any backlog, through the DMZ relay to the central platform.
4. The platform processes events as they arrive, stores them in tiers and notifies remote engineers.
5. Analytics run at the edge and centrally. Model building and fleet-level intelligence stay central.

## Sizing with example numbers

| Quantity | Calculation | Result |
|---|---|---|
| Rate after reduction, r (assumed) | | 2 Mbit/s |
| Uplink capacity, C (smallest link) | | 50 Mbit/s |
| Uplink fit | 2 is no more than half of 50 | pass |
| Edge buffer | 2 Mbit/s x 24 h x 2 margin / 8 | about 43 GB |
| Daily volume | 2 Mbit/s x 86,400 s / 8 | about 21.6 GB |
| Backlog drain after 24 h outage | 2 x 24 h / (50 - 2) | 1 hour |

## Illustrative leaf configuration

Made-up syntax and documentation-only addresses. Do not paste into a device.

```text
leaf 1
  uplink to spine1   routed   192.0.2.1/31    routing eBGP
  uplink to spine2   routed   192.0.2.3/31    routing eBGP
  multipath          equal-cost, both spines
  cell Turbine-Unit-1    boundary device, dual-homed with leaf 2
  default between cells  deny
```

## Standards worth reading

- Networking: RFC 7938 (BGP in large data centres), Clos topology, IEC 62439 (industrial redundancy).
- Segmentation and security: ISA-95, IEC 62443, NIST SP 800-82.
- Data and protocols: OPC UA (IEC 62541), MQTT and Sparkplug B, ISO 13374.
- Machinery context: API 670 (machinery protection), ISO 20816 (vibration), ISO 13373 (condition monitoring).

---

[Home](../README.md) | [Reading plan](reading-plan.md) | Previous: [ISA-95 levels](07-isa-95-levels.md)
