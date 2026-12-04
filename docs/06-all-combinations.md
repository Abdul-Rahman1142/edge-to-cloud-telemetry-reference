# All combinations

_Generated from `rules/ruleset.json` by `tools/generate.py`. Edit the rules, not this file._

[Home](../README.md) | [Reading plan](reading-plan.md) | Previous: [Security](05-security.md) | Next: [ISA-95 levels](07-isa-95-levels.md)

8,748 sets of answers lead to 90 distinct designs out of 192 possible pattern combinations. Designs are ordered from simplest to most demanding, so the document can be read as a course. Every single row is in `data/combinations.csv`.

## How to study this

1. Read the [decision framework](01-decision-framework.md).
2. Read the pattern pages: [edge](02-edge.md), [networking](03-networking.md), [cloud](04-cloud.md), then [security](05-security.md).
3. Work through the designs below in order. Each says what changed from the one before.
4. Test yourself: pick answers, predict the design, then check the dataset.

## Index

| Design | Edge | Site network | Uplink | Cloud |
|---|---|---|---|---|
| [D01](#d01) | Thin edge | Single switch or star | Single uplink, edge-initiated | Single store with batch |
| [D02](#d02) | Thin edge | Single switch or star | Single uplink, edge-initiated | Tiered store with batch |
| [D03](#d03) | Thin edge | Single switch or star | Scheduled or opportunistic sync | Single store with batch |
| [D04](#d04) | Thin edge | Collapsed core | Single uplink, edge-initiated | Single store with batch |
| [D05](#d05) | Reducing edge | Single switch or star | Single uplink, edge-initiated | Tiered store with batch |
| [D06](#d06) | Thin edge | Single switch or star | Scheduled or opportunistic sync | Tiered store with batch |
| [D07](#d07) | Thin edge | Single switch or star | One-way transfer | Single store with batch |
| [D08](#d08) | Thin edge | Resilient ring | Scheduled or opportunistic sync | Single store with batch |
| [D09](#d09) | Thin edge | Collapsed core | Single uplink, edge-initiated | Tiered store with batch |
| [D10](#d10) | Thin edge | Spine-leaf | Single uplink, edge-initiated | Single store with batch |
| [D11](#d11) | Local advisory edge | Resilient ring | Single uplink, edge-initiated | Single store with batch |
| [D12](#d12) | Thin edge | Single switch or star | One-way transfer | Tiered store with batch |
| [D13](#d13) | Thin edge | Resilient ring | Diverse dual uplink | Streaming platform |
| [D14](#d14) | Thin edge | Resilient ring | Scheduled or opportunistic sync | Tiered store with batch |
| [D15](#d15) | Thin edge | Collapsed core | Scheduled or opportunistic sync | Single store with batch |
| [D16](#d16) | Thin edge | Spine-leaf | Single uplink, edge-initiated | Tiered store with batch |
| [D17](#d17) | Reducing edge | Single switch or star | Scheduled or opportunistic sync | Tiered store with batch |
| [D18](#d18) | Reducing edge | Collapsed core | Single uplink, edge-initiated | Tiered store with batch |
| [D19](#d19) | Local advisory edge | Resilient ring | Single uplink, edge-initiated | Tiered store with batch |
| [D20](#d20) | Local advisory edge | Collapsed core | Single uplink, edge-initiated | Single store with batch |
| [D21](#d21) | Supervisory edge | Resilient ring | Single uplink, edge-initiated | Single store with batch |
| [D22](#d22) | Thin edge | Collapsed core | Diverse dual uplink | Streaming platform |
| [D23](#d23) | Thin edge | Collapsed core | Scheduled or opportunistic sync | Tiered store with batch |
| [D24](#d24) | Thin edge | Collapsed core | One-way transfer | Single store with batch |
| [D25](#d25) | Thin edge | Spine-leaf | Scheduled or opportunistic sync | Single store with batch |
| [D26](#d26) | Reducing edge | Single switch or star | One-way transfer | Tiered store with batch |
| [D27](#d27) | Reducing edge | Resilient ring | Diverse dual uplink | Streaming platform |
| [D28](#d28) | Reducing edge | Resilient ring | Scheduled or opportunistic sync | Tiered store with batch |
| [D29](#d29) | Reducing edge | Spine-leaf | Single uplink, edge-initiated | Tiered store with batch |
| [D30](#d30) | Local advisory edge | Resilient ring | Scheduled or opportunistic sync | Single store with batch |
| [D31](#d31) | Local advisory edge | Collapsed core | Single uplink, edge-initiated | Tiered store with batch |
| [D32](#d32) | Local advisory edge | Spine-leaf | Single uplink, edge-initiated | Single store with batch |
| [D33](#d33) | Supervisory edge | Resilient ring | Single uplink, edge-initiated | Tiered store with batch |
| [D34](#d34) | Supervisory edge | Collapsed core | Single uplink, edge-initiated | Single store with batch |
| [D35](#d35) | Thin edge | Resilient ring | One-way transfer | Streaming platform |
| [D36](#d36) | Thin edge | Collapsed core | One-way transfer | Tiered store with batch |
| [D37](#d37) | Thin edge | Spine-leaf | Diverse dual uplink | Streaming platform |
| [D38](#d38) | Thin edge | Spine-leaf | Scheduled or opportunistic sync | Tiered store with batch |
| [D39](#d39) | Thin edge | Spine-leaf | One-way transfer | Single store with batch |
| [D40](#d40) | Reducing edge | Collapsed core | Diverse dual uplink | Streaming platform |
| [D41](#d41) | Reducing edge | Collapsed core | Scheduled or opportunistic sync | Tiered store with batch |
| [D42](#d42) | Local advisory edge | Resilient ring | Diverse dual uplink | Streaming platform |
| [D43](#d43) | Local advisory edge | Resilient ring | Scheduled or opportunistic sync | Tiered store with batch |
| [D44](#d44) | Local advisory edge | Resilient ring | One-way transfer | Single store with batch |
| [D45](#d45) | Local advisory edge | Collapsed core | Scheduled or opportunistic sync | Single store with batch |
| [D46](#d46) | Local advisory edge | Spine-leaf | Single uplink, edge-initiated | Tiered store with batch |
| [D47](#d47) | Supervisory edge | Resilient ring | Scheduled or opportunistic sync | Single store with batch |
| [D48](#d48) | Supervisory edge | Collapsed core | Single uplink, edge-initiated | Tiered store with batch |
| [D49](#d49) | Supervisory edge | Spine-leaf | Single uplink, edge-initiated | Single store with batch |
| [D50](#d50) | Thin edge | Collapsed core | One-way transfer | Streaming platform |
| [D51](#d51) | Thin edge | Spine-leaf | One-way transfer | Tiered store with batch |
| [D52](#d52) | Reducing edge | Resilient ring | One-way transfer | Streaming platform |
| [D53](#d53) | Reducing edge | Collapsed core | One-way transfer | Tiered store with batch |
| [D54](#d54) | Reducing edge | Spine-leaf | Diverse dual uplink | Streaming platform |
| [D55](#d55) | Reducing edge | Spine-leaf | Scheduled or opportunistic sync | Tiered store with batch |
| [D56](#d56) | Local advisory edge | Resilient ring | One-way transfer | Tiered store with batch |
| [D57](#d57) | Local advisory edge | Collapsed core | Diverse dual uplink | Streaming platform |
| [D58](#d58) | Local advisory edge | Collapsed core | Scheduled or opportunistic sync | Tiered store with batch |
| [D59](#d59) | Local advisory edge | Collapsed core | One-way transfer | Single store with batch |
| [D60](#d60) | Local advisory edge | Spine-leaf | Scheduled or opportunistic sync | Single store with batch |
| [D61](#d61) | Supervisory edge | Resilient ring | Diverse dual uplink | Streaming platform |
| [D62](#d62) | Supervisory edge | Resilient ring | Scheduled or opportunistic sync | Tiered store with batch |
| [D63](#d63) | Supervisory edge | Resilient ring | One-way transfer | Single store with batch |
| [D64](#d64) | Supervisory edge | Collapsed core | Scheduled or opportunistic sync | Single store with batch |
| [D65](#d65) | Supervisory edge | Spine-leaf | Single uplink, edge-initiated | Tiered store with batch |
| [D66](#d66) | Thin edge | Spine-leaf | One-way transfer | Streaming platform |
| [D67](#d67) | Reducing edge | Collapsed core | One-way transfer | Streaming platform |
| [D68](#d68) | Reducing edge | Spine-leaf | One-way transfer | Tiered store with batch |
| [D69](#d69) | Local advisory edge | Resilient ring | One-way transfer | Streaming platform |
| [D70](#d70) | Local advisory edge | Collapsed core | One-way transfer | Tiered store with batch |
| [D71](#d71) | Local advisory edge | Spine-leaf | Diverse dual uplink | Streaming platform |
| [D72](#d72) | Local advisory edge | Spine-leaf | Scheduled or opportunistic sync | Tiered store with batch |
| [D73](#d73) | Local advisory edge | Spine-leaf | One-way transfer | Single store with batch |
| [D74](#d74) | Supervisory edge | Resilient ring | One-way transfer | Tiered store with batch |
| [D75](#d75) | Supervisory edge | Collapsed core | Diverse dual uplink | Streaming platform |
| [D76](#d76) | Supervisory edge | Collapsed core | Scheduled or opportunistic sync | Tiered store with batch |
| [D77](#d77) | Supervisory edge | Collapsed core | One-way transfer | Single store with batch |
| [D78](#d78) | Supervisory edge | Spine-leaf | Scheduled or opportunistic sync | Single store with batch |
| [D79](#d79) | Reducing edge | Spine-leaf | One-way transfer | Streaming platform |
| [D80](#d80) | Local advisory edge | Collapsed core | One-way transfer | Streaming platform |
| [D81](#d81) | Local advisory edge | Spine-leaf | One-way transfer | Tiered store with batch |
| [D82](#d82) | Supervisory edge | Resilient ring | One-way transfer | Streaming platform |
| [D83](#d83) | Supervisory edge | Collapsed core | One-way transfer | Tiered store with batch |
| [D84](#d84) | Supervisory edge | Spine-leaf | Diverse dual uplink | Streaming platform |
| [D85](#d85) | Supervisory edge | Spine-leaf | Scheduled or opportunistic sync | Tiered store with batch |
| [D86](#d86) | Supervisory edge | Spine-leaf | One-way transfer | Single store with batch |
| [D87](#d87) | Local advisory edge | Spine-leaf | One-way transfer | Streaming platform |
| [D88](#d88) | Supervisory edge | Collapsed core | One-way transfer | Streaming platform |
| [D89](#d89) | Supervisory edge | Spine-leaf | One-way transfer | Tiered store with batch |
| [D90](#d90) | Supervisory edge | Spine-leaf | One-way transfer | Streaming platform |

## D01

[Back to index](#index)

Thin edge + Single switch or star + Single uplink, edge-initiated + Single store with batch

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `star` | One switch, or access switches around one central switch. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | small |
| data_rate | low |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-99: Small location with no on-site output and no short off-site deadline.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 36 (36 with no flag). **Flags that can apply:** none.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `low`, latency = `relaxed`, connectivity = `intermittent`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D02

[Back to index](#index)

Thin edge + Single switch or star + Single uplink, edge-initiated + Tiered store with batch

**Changed from D01:** Cloud: Single store with batch to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `star` | One switch, or access switches around one central switch. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | low, mid |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-99: Small location with no on-site output and no short off-site deadline.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 72 (72 with no flag). **Flags that can apply:** none.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `mid`, latency = `relaxed`, connectivity = `intermittent`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D03

[Back to index](#index)

Thin edge + Single switch or star + Scheduled or opportunistic sync + Single store with batch

**Changed from D02:** Uplink: Single uplink, edge-initiated to Scheduled or opportunistic sync; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `star` | One switch, or access switches around one central switch. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | small |
| data_rate | low |
| latency | relaxed |
| connectivity | mostly_offline |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-99: Small location with no on-site output and no short off-site deadline.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 18 (16 with no flag). **Flags that can apply:** CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `low`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D04

[Back to index](#index)

Thin edge + Collapsed core + Single uplink, edge-initiated + Single store with batch

**Changed from D03:** Site network: Single switch or star to Collapsed core; Uplink: Scheduled or opportunistic sync to Single uplink, edge-initiated.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | large |
| data_rate | low |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 36 (24 with no flag). **Flags that can apply:** CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `low`, latency = `relaxed`, connectivity = `intermittent`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D05

[Back to index](#index)

Reducing edge + Single switch or star + Single uplink, edge-initiated + Tiered store with batch

**Changed from D04:** Edge: Thin edge to Reducing edge; Site network: Collapsed core to Single switch or star; Cloud: Single store with batch to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `star` | One switch, or access switches around one central switch. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | high |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-99: Small location with no on-site output and no short off-site deadline.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.

**Rows:** 54 (54 with no flag). **Flags that can apply:** none.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `relaxed`, connectivity = `intermittent`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D06

[Back to index](#index)

Thin edge + Single switch or star + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D05:** Edge: Reducing edge to Thin edge; Uplink: Single uplink, edge-initiated to Scheduled or opportunistic sync.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `star` | One switch, or access switches around one central switch. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | low, mid |
| latency | relaxed |
| connectivity | mostly_offline |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-99: Small location with no on-site output and no short off-site deadline.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 36 (32 with no flag). **Flags that can apply:** CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `mid`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D07

[Back to index](#index)

Thin edge + Single switch or star + One-way transfer + Single store with batch

**Changed from D06:** Uplink: Scheduled or opportunistic sync to One-way transfer; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `star` | One switch, or access switches around one central switch. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | small |
| data_rate | low |
| latency | relaxed |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-99: Small location with no on-site output and no short off-site deadline.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 18 (16 with no flag). **Flags that can apply:** CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `low`, latency = `relaxed`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D08

[Back to index](#index)

Thin edge + Resilient ring + Scheduled or opportunistic sync + Single store with batch

**Changed from D07:** Site network: Single switch or star to Resilient ring; Uplink: One-way transfer to Scheduled or opportunistic sync.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | small |
| data_rate | low |
| latency | moderate, fast |
| connectivity | mostly_offline |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-04: A short off-site deadline is also an availability need: one switch failure must not stop collection.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 36 (0 with no flag). **Flags that can apply:** CF-03, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `low`, latency = `fast`, connectivity = `mostly_offline`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `requirement_conflict`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D09

[Back to index](#index)

Thin edge + Collapsed core + Single uplink, edge-initiated + Tiered store with batch

**Changed from D08:** Site network: Resilient ring to Collapsed core; Uplink: Scheduled or opportunistic sync to Single uplink, edge-initiated; Cloud: Single store with batch to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | low, mid |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 72 (48 with no flag). **Flags that can apply:** CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `mid`, latency = `relaxed`, connectivity = `intermittent`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D10

[Back to index](#index)

Thin edge + Spine-leaf + Single uplink, edge-initiated + Single store with batch

**Changed from D09:** Site network: Collapsed core to Spine-leaf; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | very_large |
| data_rate | low |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 36 (12 with no flag). **Flags that can apply:** CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `low`, latency = `relaxed`, connectivity = `intermittent`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D11

[Back to index](#index)

Local advisory edge + Resilient ring + Single uplink, edge-initiated + Single store with batch

**Changed from D10:** Edge: Thin edge to Local advisory edge; Site network: Spine-leaf to Resilient ring.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | small |
| data_rate | low |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 36 (36 with no flag). **Flags that can apply:** none.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `low`, latency = `relaxed`, connectivity = `intermittent`, result_use = `local_advisory`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D12

[Back to index](#index)

Thin edge + Single switch or star + One-way transfer + Tiered store with batch

**Changed from D11:** Edge: Local advisory edge to Thin edge; Site network: Resilient ring to Single switch or star; Uplink: Single uplink, edge-initiated to One-way transfer; Cloud: Single store with batch to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `star` | One switch, or access switches around one central switch. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | low, mid |
| latency | relaxed |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-99: Small location with no on-site output and no short off-site deadline.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 36 (32 with no flag). **Flags that can apply:** CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `mid`, latency = `relaxed`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D13

[Back to index](#index)

Thin edge + Resilient ring + Diverse dual uplink + Streaming platform

**Changed from D12:** Site network: Single switch or star to Resilient ring; Uplink: One-way transfer to Diverse dual uplink; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `diverse-uplink` | Two links on different media or carriers with automatic failover and priority for live data. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | low, mid |
| latency | moderate, fast |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-04: A short off-site deadline is also an availability need: one switch failure must not stop collection.
- Uplink, UP-03: Normal outages of a single link can exceed an off-site deadline under 15 min.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 216 (108 with no flag). **Flags that can apply:** CF-04.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `low`, latency = `fast`, connectivity = `reliable`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D14

[Back to index](#index)

Thin edge + Resilient ring + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D13:** Uplink: Diverse dual uplink to Scheduled or opportunistic sync; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | low, mid |
| latency | moderate, fast |
| connectivity | mostly_offline |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-04: A short off-site deadline is also an availability need: one switch failure must not stop collection.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 72 (0 with no flag). **Flags that can apply:** CF-03, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `mid`, latency = `fast`, connectivity = `mostly_offline`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `requirement_conflict`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D15

[Back to index](#index)

Thin edge + Collapsed core + Scheduled or opportunistic sync + Single store with batch

**Changed from D14:** Site network: Resilient ring to Collapsed core; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | large |
| data_rate | low |
| latency | any |
| connectivity | mostly_offline |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 54 (12 with no flag). **Flags that can apply:** CF-03, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `low`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D16

[Back to index](#index)

Thin edge + Spine-leaf + Single uplink, edge-initiated + Tiered store with batch

**Changed from D15:** Site network: Collapsed core to Spine-leaf; Uplink: Scheduled or opportunistic sync to Single uplink, edge-initiated; Cloud: Single store with batch to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | low, mid |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 72 (24 with no flag). **Flags that can apply:** CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `mid`, latency = `relaxed`, connectivity = `intermittent`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D17

[Back to index](#index)

Reducing edge + Single switch or star + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D16:** Edge: Thin edge to Reducing edge; Site network: Spine-leaf to Single switch or star; Uplink: Single uplink, edge-initiated to Scheduled or opportunistic sync.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `star` | One switch, or access switches around one central switch. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | high |
| latency | relaxed |
| connectivity | mostly_offline |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-99: Small location with no on-site output and no short off-site deadline.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.

**Rows:** 27 (24 with no flag). **Flags that can apply:** CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D18

[Back to index](#index)

Reducing edge + Collapsed core + Single uplink, edge-initiated + Tiered store with batch

**Changed from D17:** Site network: Single switch or star to Collapsed core; Uplink: Scheduled or opportunistic sync to Single uplink, edge-initiated.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | high |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.

**Rows:** 54 (36 with no flag). **Flags that can apply:** CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `relaxed`, connectivity = `intermittent`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D19

[Back to index](#index)

Local advisory edge + Resilient ring + Single uplink, edge-initiated + Tiered store with batch

**Changed from D18:** Edge: Reducing edge to Local advisory edge; Site network: Collapsed core to Resilient ring.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | any |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 126 (108 with no flag). **Flags that can apply:** CF-06.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `relaxed`, connectivity = `intermittent`, result_use = `local_advisory`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D20

[Back to index](#index)

Local advisory edge + Collapsed core + Single uplink, edge-initiated + Single store with batch

**Changed from D19:** Site network: Resilient ring to Collapsed core; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | large |
| data_rate | low |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 36 (24 with no flag). **Flags that can apply:** CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `low`, latency = `relaxed`, connectivity = `intermittent`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D21

[Back to index](#index)

Supervisory edge + Resilient ring + Single uplink, edge-initiated + Single store with batch

**Changed from D20:** Edge: Local advisory edge to Supervisory edge; Site network: Collapsed core to Resilient ring.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | small |
| data_rate | low |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 36 (8 with no flag). **Flags that can apply:** CF-01, CF-02.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `low`, latency = `relaxed`, connectivity = `intermittent`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D22

[Back to index](#index)

Thin edge + Collapsed core + Diverse dual uplink + Streaming platform

**Changed from D21:** Edge: Supervisory edge to Thin edge; Site network: Resilient ring to Collapsed core; Uplink: Single uplink, edge-initiated to Diverse dual uplink; Cloud: Single store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `diverse-uplink` | Two links on different media or carriers with automatic failover and priority for live data. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | low, mid |
| latency | moderate, fast |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-03: Normal outages of a single link can exceed an off-site deadline under 15 min.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 216 (72 with no flag). **Flags that can apply:** CF-04, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `low`, latency = `fast`, connectivity = `reliable`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D23

[Back to index](#index)

Thin edge + Collapsed core + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D22:** Uplink: Diverse dual uplink to Scheduled or opportunistic sync; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | low, mid |
| latency | any |
| connectivity | mostly_offline |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 108 (24 with no flag). **Flags that can apply:** CF-03, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `mid`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D24

[Back to index](#index)

Thin edge + Collapsed core + One-way transfer + Single store with batch

**Changed from D23:** Uplink: Scheduled or opportunistic sync to One-way transfer; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | large |
| data_rate | low |
| latency | relaxed |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 18 (12 with no flag). **Flags that can apply:** CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `low`, latency = `relaxed`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D25

[Back to index](#index)

Thin edge + Spine-leaf + Scheduled or opportunistic sync + Single store with batch

**Changed from D24:** Site network: Collapsed core to Spine-leaf; Uplink: One-way transfer to Scheduled or opportunistic sync.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | very_large |
| data_rate | low |
| latency | any |
| connectivity | mostly_offline |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 54 (6 with no flag). **Flags that can apply:** CF-03, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `low`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D26

[Back to index](#index)

Reducing edge + Single switch or star + One-way transfer + Tiered store with batch

**Changed from D25:** Edge: Thin edge to Reducing edge; Site network: Spine-leaf to Single switch or star; Uplink: Scheduled or opportunistic sync to One-way transfer; Cloud: Single store with batch to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `star` | One switch, or access switches around one central switch. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | high |
| latency | relaxed |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-99: Small location with no on-site output and no short off-site deadline.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.

**Rows:** 27 (24 with no flag). **Flags that can apply:** CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `relaxed`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D27

[Back to index](#index)

Reducing edge + Resilient ring + Diverse dual uplink + Streaming platform

**Changed from D26:** Site network: Single switch or star to Resilient ring; Uplink: One-way transfer to Diverse dual uplink; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `diverse-uplink` | Two links on different media or carriers with automatic failover and priority for live data. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | high |
| latency | moderate, fast |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-04: A short off-site deadline is also an availability need: one switch failure must not stop collection.
- Uplink, UP-03: Normal outages of a single link can exceed an off-site deadline under 15 min.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 108 (54 with no flag). **Flags that can apply:** CF-04.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `fast`, connectivity = `reliable`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D28

[Back to index](#index)

Reducing edge + Resilient ring + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D27:** Uplink: Diverse dual uplink to Scheduled or opportunistic sync; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | high |
| latency | moderate, fast |
| connectivity | mostly_offline |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-04: A short off-site deadline is also an availability need: one switch failure must not stop collection.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.

**Rows:** 54 (0 with no flag). **Flags that can apply:** CF-03, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `fast`, connectivity = `mostly_offline`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `requirement_conflict`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D29

[Back to index](#index)

Reducing edge + Spine-leaf + Single uplink, edge-initiated + Tiered store with batch

**Changed from D28:** Site network: Resilient ring to Spine-leaf; Uplink: Scheduled or opportunistic sync to Single uplink, edge-initiated.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | high |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.

**Rows:** 54 (18 with no flag). **Flags that can apply:** CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `relaxed`, connectivity = `intermittent`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D30

[Back to index](#index)

Local advisory edge + Resilient ring + Scheduled or opportunistic sync + Single store with batch

**Changed from D29:** Edge: Reducing edge to Local advisory edge; Site network: Spine-leaf to Resilient ring; Uplink: Single uplink, edge-initiated to Scheduled or opportunistic sync; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | small |
| data_rate | low |
| latency | any |
| connectivity | mostly_offline |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 54 (16 with no flag). **Flags that can apply:** CF-03, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `low`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `local_advisory`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D31

[Back to index](#index)

Local advisory edge + Collapsed core + Single uplink, edge-initiated + Tiered store with batch

**Changed from D30:** Site network: Resilient ring to Collapsed core; Uplink: Scheduled or opportunistic sync to Single uplink, edge-initiated; Cloud: Single store with batch to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | any |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 126 (84 with no flag). **Flags that can apply:** CF-06, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `relaxed`, connectivity = `intermittent`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D32

[Back to index](#index)

Local advisory edge + Spine-leaf + Single uplink, edge-initiated + Single store with batch

**Changed from D31:** Site network: Collapsed core to Spine-leaf; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | very_large |
| data_rate | low |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 36 (12 with no flag). **Flags that can apply:** CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `low`, latency = `relaxed`, connectivity = `intermittent`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D33

[Back to index](#index)

Supervisory edge + Resilient ring + Single uplink, edge-initiated + Tiered store with batch

**Changed from D32:** Edge: Local advisory edge to Supervisory edge; Site network: Spine-leaf to Resilient ring; Cloud: Single store with batch to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | any |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 126 (28 with no flag). **Flags that can apply:** CF-01, CF-02, CF-06.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `relaxed`, connectivity = `intermittent`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D34

[Back to index](#index)

Supervisory edge + Collapsed core + Single uplink, edge-initiated + Single store with batch

**Changed from D33:** Site network: Resilient ring to Collapsed core; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | large |
| data_rate | low |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 36 (8 with no flag). **Flags that can apply:** CF-01, CF-02, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `low`, latency = `relaxed`, connectivity = `intermittent`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D35

[Back to index](#index)

Thin edge + Resilient ring + One-way transfer + Streaming platform

**Changed from D34:** Edge: Supervisory edge to Thin edge; Site network: Collapsed core to Resilient ring; Uplink: Single uplink, edge-initiated to One-way transfer; Cloud: Single store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | low, mid |
| latency | moderate, fast |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-04: A short off-site deadline is also an availability need: one switch failure must not stop collection.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 108 (0 with no flag). **Flags that can apply:** CF-05, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `low`, latency = `fast`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `residual_risk`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D36

[Back to index](#index)

Thin edge + Collapsed core + One-way transfer + Tiered store with batch

**Changed from D35:** Site network: Resilient ring to Collapsed core; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | low, mid |
| latency | relaxed |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 36 (24 with no flag). **Flags that can apply:** CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `mid`, latency = `relaxed`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D37

[Back to index](#index)

Thin edge + Spine-leaf + Diverse dual uplink + Streaming platform

**Changed from D36:** Site network: Collapsed core to Spine-leaf; Uplink: One-way transfer to Diverse dual uplink; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `diverse-uplink` | Two links on different media or carriers with automatic failover and priority for live data. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | low, mid |
| latency | moderate, fast |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-03: Normal outages of a single link can exceed an off-site deadline under 15 min.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 216 (36 with no flag). **Flags that can apply:** CF-04, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `low`, latency = `fast`, connectivity = `reliable`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D38

[Back to index](#index)

Thin edge + Spine-leaf + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D37:** Uplink: Diverse dual uplink to Scheduled or opportunistic sync; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | low, mid |
| latency | any |
| connectivity | mostly_offline |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 108 (12 with no flag). **Flags that can apply:** CF-03, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `mid`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D39

[Back to index](#index)

Thin edge + Spine-leaf + One-way transfer + Single store with batch

**Changed from D38:** Uplink: Scheduled or opportunistic sync to One-way transfer; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | very_large |
| data_rate | low |
| latency | relaxed |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 18 (6 with no flag). **Flags that can apply:** CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `low`, latency = `relaxed`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D40

[Back to index](#index)

Reducing edge + Collapsed core + Diverse dual uplink + Streaming platform

**Changed from D39:** Edge: Thin edge to Reducing edge; Site network: Spine-leaf to Collapsed core; Uplink: One-way transfer to Diverse dual uplink; Cloud: Single store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `diverse-uplink` | Two links on different media or carriers with automatic failover and priority for live data. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | high |
| latency | moderate, fast |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-03: Normal outages of a single link can exceed an off-site deadline under 15 min.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 108 (36 with no flag). **Flags that can apply:** CF-04, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `fast`, connectivity = `reliable`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D41

[Back to index](#index)

Reducing edge + Collapsed core + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D40:** Uplink: Diverse dual uplink to Scheduled or opportunistic sync; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | high |
| latency | any |
| connectivity | mostly_offline |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.

**Rows:** 81 (18 with no flag). **Flags that can apply:** CF-03, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D42

[Back to index](#index)

Local advisory edge + Resilient ring + Diverse dual uplink + Streaming platform

**Changed from D41:** Edge: Reducing edge to Local advisory edge; Site network: Collapsed core to Resilient ring; Uplink: Scheduled or opportunistic sync to Diverse dual uplink; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `diverse-uplink` | Two links on different media or carriers with automatic failover and priority for live data. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | any |
| latency | moderate, fast |
| connectivity | reliable, intermittent |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-03: Normal outages of a single link can exceed an off-site deadline under 15 min.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 324 (144 with no flag). **Flags that can apply:** CF-04, CF-06.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `fast`, connectivity = `reliable`, result_use = `local_advisory`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D43

[Back to index](#index)

Local advisory edge + Resilient ring + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D42:** Uplink: Diverse dual uplink to Scheduled or opportunistic sync; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | any |
| latency | any |
| connectivity | mostly_offline |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 189 (50 with no flag). **Flags that can apply:** CF-03, CF-06, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `local_advisory`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D44

[Back to index](#index)

Local advisory edge + Resilient ring + One-way transfer + Single store with batch

**Changed from D43:** Uplink: Scheduled or opportunistic sync to One-way transfer; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | small |
| data_rate | low |
| latency | relaxed |
| connectivity | one_way |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 18 (16 with no flag). **Flags that can apply:** CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `low`, latency = `relaxed`, connectivity = `one_way`, result_use = `local_advisory`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-17, XT-21, XT-22.

## D45

[Back to index](#index)

Local advisory edge + Collapsed core + Scheduled or opportunistic sync + Single store with batch

**Changed from D44:** Site network: Resilient ring to Collapsed core; Uplink: One-way transfer to Scheduled or opportunistic sync.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | large |
| data_rate | low |
| latency | any |
| connectivity | mostly_offline |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 54 (12 with no flag). **Flags that can apply:** CF-03, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `low`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D46

[Back to index](#index)

Local advisory edge + Spine-leaf + Single uplink, edge-initiated + Tiered store with batch

**Changed from D45:** Site network: Collapsed core to Spine-leaf; Uplink: Scheduled or opportunistic sync to Single uplink, edge-initiated; Cloud: Single store with batch to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | any |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 126 (42 with no flag). **Flags that can apply:** CF-06, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `relaxed`, connectivity = `intermittent`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D47

[Back to index](#index)

Supervisory edge + Resilient ring + Scheduled or opportunistic sync + Single store with batch

**Changed from D46:** Edge: Local advisory edge to Supervisory edge; Site network: Spine-leaf to Resilient ring; Uplink: Single uplink, edge-initiated to Scheduled or opportunistic sync; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | small |
| data_rate | low |
| latency | any |
| connectivity | mostly_offline |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 54 (4 with no flag). **Flags that can apply:** CF-01, CF-02, CF-03, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `low`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D48

[Back to index](#index)

Supervisory edge + Collapsed core + Single uplink, edge-initiated + Tiered store with batch

**Changed from D47:** Site network: Resilient ring to Collapsed core; Uplink: Scheduled or opportunistic sync to Single uplink, edge-initiated; Cloud: Single store with batch to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | any |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 126 (28 with no flag). **Flags that can apply:** CF-01, CF-02, CF-06, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `relaxed`, connectivity = `intermittent`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D49

[Back to index](#index)

Supervisory edge + Spine-leaf + Single uplink, edge-initiated + Single store with batch

**Changed from D48:** Site network: Collapsed core to Spine-leaf; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | very_large |
| data_rate | low |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 36 (8 with no flag). **Flags that can apply:** CF-01, CF-02, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `low`, latency = `relaxed`, connectivity = `intermittent`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D50

[Back to index](#index)

Thin edge + Collapsed core + One-way transfer + Streaming platform

**Changed from D49:** Edge: Supervisory edge to Thin edge; Site network: Spine-leaf to Collapsed core; Uplink: Single uplink, edge-initiated to One-way transfer; Cloud: Single store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | low, mid |
| latency | moderate, fast |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 108 (0 with no flag). **Flags that can apply:** CF-05, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `low`, latency = `fast`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `residual_risk`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D51

[Back to index](#index)

Thin edge + Spine-leaf + One-way transfer + Tiered store with batch

**Changed from D50:** Site network: Collapsed core to Spine-leaf; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | low, mid |
| latency | relaxed |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 36 (12 with no flag). **Flags that can apply:** CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `mid`, latency = `relaxed`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D52

[Back to index](#index)

Reducing edge + Resilient ring + One-way transfer + Streaming platform

**Changed from D51:** Edge: Thin edge to Reducing edge; Site network: Spine-leaf to Resilient ring; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | high |
| latency | moderate, fast |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-04: A short off-site deadline is also an availability need: one switch failure must not stop collection.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 54 (0 with no flag). **Flags that can apply:** CF-05, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `fast`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `lean`, security = `baseline`. Status: `residual_risk`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D53

[Back to index](#index)

Reducing edge + Collapsed core + One-way transfer + Tiered store with batch

**Changed from D52:** Site network: Resilient ring to Collapsed core; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | high |
| latency | relaxed |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.

**Rows:** 27 (18 with no flag). **Flags that can apply:** CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `relaxed`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D54

[Back to index](#index)

Reducing edge + Spine-leaf + Diverse dual uplink + Streaming platform

**Changed from D53:** Site network: Collapsed core to Spine-leaf; Uplink: One-way transfer to Diverse dual uplink; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `diverse-uplink` | Two links on different media or carriers with automatic failover and priority for live data. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | high |
| latency | moderate, fast |
| connectivity | reliable, intermittent |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-03: Normal outages of a single link can exceed an off-site deadline under 15 min.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 108 (18 with no flag). **Flags that can apply:** CF-04, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `fast`, connectivity = `reliable`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D55

[Back to index](#index)

Reducing edge + Spine-leaf + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D54:** Uplink: Diverse dual uplink to Scheduled or opportunistic sync; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | high |
| latency | any |
| connectivity | mostly_offline |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.

**Rows:** 81 (9 with no flag). **Flags that can apply:** CF-03, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-21, XT-22.

## D56

[Back to index](#index)

Local advisory edge + Resilient ring + One-way transfer + Tiered store with batch

**Changed from D55:** Edge: Reducing edge to Local advisory edge; Site network: Spine-leaf to Resilient ring; Uplink: Scheduled or opportunistic sync to One-way transfer.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | any |
| latency | relaxed |
| connectivity | one_way |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 63 (50 with no flag). **Flags that can apply:** CF-06, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `relaxed`, connectivity = `one_way`, result_use = `local_advisory`, cost_ops = `lean`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-17, XT-21, XT-22.

## D57

[Back to index](#index)

Local advisory edge + Collapsed core + Diverse dual uplink + Streaming platform

**Changed from D56:** Site network: Resilient ring to Collapsed core; Uplink: One-way transfer to Diverse dual uplink; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `diverse-uplink` | Two links on different media or carriers with automatic failover and priority for live data. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | any |
| latency | moderate, fast |
| connectivity | reliable, intermittent |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-03: Normal outages of a single link can exceed an off-site deadline under 15 min.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 324 (108 with no flag). **Flags that can apply:** CF-04, CF-06, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `fast`, connectivity = `reliable`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D58

[Back to index](#index)

Local advisory edge + Collapsed core + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D57:** Uplink: Diverse dual uplink to Scheduled or opportunistic sync; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | any |
| latency | any |
| connectivity | mostly_offline |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 189 (42 with no flag). **Flags that can apply:** CF-03, CF-06, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D59

[Back to index](#index)

Local advisory edge + Collapsed core + One-way transfer + Single store with batch

**Changed from D58:** Uplink: Scheduled or opportunistic sync to One-way transfer; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | large |
| data_rate | low |
| latency | relaxed |
| connectivity | one_way |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 18 (12 with no flag). **Flags that can apply:** CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `low`, latency = `relaxed`, connectivity = `one_way`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-17, XT-21, XT-22.

## D60

[Back to index](#index)

Local advisory edge + Spine-leaf + Scheduled or opportunistic sync + Single store with batch

**Changed from D59:** Site network: Collapsed core to Spine-leaf; Uplink: One-way transfer to Scheduled or opportunistic sync.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | very_large |
| data_rate | low |
| latency | any |
| connectivity | mostly_offline |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 54 (6 with no flag). **Flags that can apply:** CF-03, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `low`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D61

[Back to index](#index)

Supervisory edge + Resilient ring + Diverse dual uplink + Streaming platform

**Changed from D60:** Edge: Local advisory edge to Supervisory edge; Site network: Spine-leaf to Resilient ring; Uplink: Scheduled or opportunistic sync to Diverse dual uplink; Cloud: Single store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `diverse-uplink` | Two links on different media or carriers with automatic failover and priority for live data. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | any |
| latency | moderate, fast |
| connectivity | reliable, intermittent |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-03: Normal outages of a single link can exceed an off-site deadline under 15 min.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 324 (36 with no flag). **Flags that can apply:** CF-01, CF-02, CF-04, CF-06.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `fast`, connectivity = `reliable`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D62

[Back to index](#index)

Supervisory edge + Resilient ring + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D61:** Uplink: Diverse dual uplink to Scheduled or opportunistic sync; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | any |
| latency | any |
| connectivity | mostly_offline |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 189 (14 with no flag). **Flags that can apply:** CF-01, CF-02, CF-03, CF-06, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D63

[Back to index](#index)

Supervisory edge + Resilient ring + One-way transfer + Single store with batch

**Changed from D62:** Uplink: Scheduled or opportunistic sync to One-way transfer; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | small |
| data_rate | low |
| latency | relaxed |
| connectivity | one_way |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 18 (4 with no flag). **Flags that can apply:** CF-01, CF-02, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `low`, latency = `relaxed`, connectivity = `one_way`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-17, XT-21, XT-22.

## D64

[Back to index](#index)

Supervisory edge + Collapsed core + Scheduled or opportunistic sync + Single store with batch

**Changed from D63:** Site network: Resilient ring to Collapsed core; Uplink: One-way transfer to Scheduled or opportunistic sync.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | large |
| data_rate | low |
| latency | any |
| connectivity | mostly_offline |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 54 (4 with no flag). **Flags that can apply:** CF-01, CF-02, CF-03, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `low`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D65

[Back to index](#index)

Supervisory edge + Spine-leaf + Single uplink, edge-initiated + Tiered store with batch

**Changed from D64:** Site network: Collapsed core to Spine-leaf; Uplink: Scheduled or opportunistic sync to Single uplink, edge-initiated; Cloud: Single store with batch to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `single-uplink` | One link per location, outbound connections only, store-and-forward, to the central platform without a hub. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | any |
| latency | relaxed |
| connectivity | reliable, intermittent |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-99: No off-site deadline under 15 min. Store-and-forward preserves data; a longer stated deadline is checked against outages by CF-11.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 126 (28 with no flag). **Flags that can apply:** CF-01, CF-02, CF-06, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `relaxed`, connectivity = `intermittent`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D66

[Back to index](#index)

Thin edge + Spine-leaf + One-way transfer + Streaming platform

**Changed from D65:** Edge: Supervisory edge to Thin edge; Uplink: Single uplink, edge-initiated to One-way transfer; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `thin-edge` | Acquire read-only, timestamp at source, buffer and forward without loss. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | low, mid |
| latency | moderate, fast |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-99: Results are used off site and raw data fits, so store-and-forward is enough.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 108 (0 with no flag). **Flags that can apply:** CF-05, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `low`, latency = `fast`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `residual_risk`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D67

[Back to index](#index)

Reducing edge + Collapsed core + One-way transfer + Streaming platform

**Changed from D66:** Edge: Thin edge to Reducing edge; Site network: Spine-leaf to Collapsed core.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | high |
| latency | moderate, fast |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 54 (0 with no flag). **Flags that can apply:** CF-05, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `fast`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `residual_risk`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D68

[Back to index](#index)

Reducing edge + Spine-leaf + One-way transfer + Tiered store with batch

**Changed from D67:** Site network: Collapsed core to Spine-leaf; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | high |
| latency | relaxed |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.

**Rows:** 27 (9 with no flag). **Flags that can apply:** CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `relaxed`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D69

[Back to index](#index)

Local advisory edge + Resilient ring + One-way transfer + Streaming platform

**Changed from D68:** Edge: Reducing edge to Local advisory edge; Site network: Spine-leaf to Resilient ring; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | any |
| latency | moderate, fast |
| connectivity | one_way |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 162 (0 with no flag). **Flags that can apply:** CF-05, CF-06, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `fast`, connectivity = `one_way`, result_use = `local_advisory`, cost_ops = `lean`, security = `baseline`. Status: `residual_risk`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-17, XT-21, XT-22.

## D70

[Back to index](#index)

Local advisory edge + Collapsed core + One-way transfer + Tiered store with batch

**Changed from D69:** Site network: Resilient ring to Collapsed core; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | any |
| latency | relaxed |
| connectivity | one_way |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 63 (42 with no flag). **Flags that can apply:** CF-06, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `relaxed`, connectivity = `one_way`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-17, XT-21, XT-22.

## D71

[Back to index](#index)

Local advisory edge + Spine-leaf + Diverse dual uplink + Streaming platform

**Changed from D70:** Site network: Collapsed core to Spine-leaf; Uplink: One-way transfer to Diverse dual uplink; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `diverse-uplink` | Two links on different media or carriers with automatic failover and priority for live data. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | any |
| latency | moderate, fast |
| connectivity | reliable, intermittent |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-03: Normal outages of a single link can exceed an off-site deadline under 15 min.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 324 (54 with no flag). **Flags that can apply:** CF-04, CF-06, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `fast`, connectivity = `reliable`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D72

[Back to index](#index)

Local advisory edge + Spine-leaf + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D71:** Uplink: Diverse dual uplink to Scheduled or opportunistic sync; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | any |
| latency | any |
| connectivity | mostly_offline |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 189 (21 with no flag). **Flags that can apply:** CF-03, CF-06, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-21, XT-22.

## D73

[Back to index](#index)

Local advisory edge + Spine-leaf + One-way transfer + Single store with batch

**Changed from D72:** Uplink: Scheduled or opportunistic sync to One-way transfer; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | very_large |
| data_rate | low |
| latency | relaxed |
| connectivity | one_way |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 18 (6 with no flag). **Flags that can apply:** CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `low`, latency = `relaxed`, connectivity = `one_way`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-17, XT-21, XT-22.

## D74

[Back to index](#index)

Supervisory edge + Resilient ring + One-way transfer + Tiered store with batch

**Changed from D73:** Edge: Local advisory edge to Supervisory edge; Site network: Spine-leaf to Resilient ring; Cloud: Single store with batch to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | any |
| latency | relaxed |
| connectivity | one_way |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 63 (14 with no flag). **Flags that can apply:** CF-01, CF-02, CF-06, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `relaxed`, connectivity = `one_way`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-17, XT-21, XT-22.

## D75

[Back to index](#index)

Supervisory edge + Collapsed core + Diverse dual uplink + Streaming platform

**Changed from D74:** Site network: Resilient ring to Collapsed core; Uplink: One-way transfer to Diverse dual uplink; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `diverse-uplink` | Two links on different media or carriers with automatic failover and priority for live data. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | any |
| latency | moderate, fast |
| connectivity | reliable, intermittent |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-03: Normal outages of a single link can exceed an off-site deadline under 15 min.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 324 (36 with no flag). **Flags that can apply:** CF-01, CF-02, CF-04, CF-06, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `fast`, connectivity = `reliable`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D76

[Back to index](#index)

Supervisory edge + Collapsed core + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D75:** Uplink: Diverse dual uplink to Scheduled or opportunistic sync; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | any |
| latency | any |
| connectivity | mostly_offline |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 189 (14 with no flag). **Flags that can apply:** CF-01, CF-02, CF-03, CF-06, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D77

[Back to index](#index)

Supervisory edge + Collapsed core + One-way transfer + Single store with batch

**Changed from D76:** Uplink: Scheduled or opportunistic sync to One-way transfer; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | large |
| data_rate | low |
| latency | relaxed |
| connectivity | one_way |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 18 (4 with no flag). **Flags that can apply:** CF-01, CF-02, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `low`, latency = `relaxed`, connectivity = `one_way`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-17, XT-21, XT-22.

## D78

[Back to index](#index)

Supervisory edge + Spine-leaf + Scheduled or opportunistic sync + Single store with batch

**Changed from D77:** Site network: Collapsed core to Spine-leaf; Uplink: One-way transfer to Scheduled or opportunistic sync.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | very_large |
| data_rate | low |
| latency | any |
| connectivity | mostly_offline |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 54 (4 with no flag). **Flags that can apply:** CF-01, CF-02, CF-03, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `low`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D79

[Back to index](#index)

Reducing edge + Spine-leaf + One-way transfer + Streaming platform

**Changed from D78:** Edge: Supervisory edge to Reducing edge; Uplink: Scheduled or opportunistic sync to One-way transfer; Cloud: Single store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `reducing-edge` | Thin edge plus deterministic, model-free reduction: features, statistics, report-by-exception, spectral bands, event-triggered raw capture. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | high |
| latency | moderate, fast |
| connectivity | one_way |
| result_use | remote_insight |
| cost_ops | any |

**Why:**

- Edge, EDGE-03: Raw data does not fit the link or is uneconomic to send.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 54 (0 with no flag). **Flags that can apply:** CF-05, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `fast`, connectivity = `one_way`, result_use = `remote_insight`, cost_ops = `mature`, security = `baseline`. Status: `residual_risk`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-16, XT-17, XT-21, XT-22.

## D80

[Back to index](#index)

Local advisory edge + Collapsed core + One-way transfer + Streaming platform

**Changed from D79:** Edge: Reducing edge to Local advisory edge; Site network: Spine-leaf to Collapsed core.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | any |
| latency | moderate, fast |
| connectivity | one_way |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 162 (0 with no flag). **Flags that can apply:** CF-05, CF-06, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `fast`, connectivity = `one_way`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `residual_risk`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-17, XT-21, XT-22.

## D81

[Back to index](#index)

Local advisory edge + Spine-leaf + One-way transfer + Tiered store with batch

**Changed from D80:** Site network: Collapsed core to Spine-leaf; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | any |
| latency | relaxed |
| connectivity | one_way |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 63 (21 with no flag). **Flags that can apply:** CF-06, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `relaxed`, connectivity = `one_way`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-17, XT-21, XT-22.

## D82

[Back to index](#index)

Supervisory edge + Resilient ring + One-way transfer + Streaming platform

**Changed from D81:** Edge: Local advisory edge to Supervisory edge; Site network: Spine-leaf to Resilient ring; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `resilient-ring` | A ring or dual-homed arrangement of the added network so that one link or switch failure does not stop on-site outputs or collection needed for an off-site deadline. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | small |
| data_rate | any |
| latency | moderate, fast |
| connectivity | one_way |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-03: On-site outputs need the network to survive one failure.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 162 (0 with no flag). **Flags that can apply:** CF-01, CF-02, CF-05, CF-06, CF-07.

**Example answers:** sites = `few`, endpoints = `small`, data_rate = `high`, latency = `fast`, connectivity = `one_way`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `residual_risk`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-17, XT-21, XT-22.

## D83

[Back to index](#index)

Supervisory edge + Collapsed core + One-way transfer + Tiered store with batch

**Changed from D82:** Site network: Resilient ring to Collapsed core; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | any |
| latency | relaxed |
| connectivity | one_way |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 63 (14 with no flag). **Flags that can apply:** CF-01, CF-02, CF-06, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `relaxed`, connectivity = `one_way`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-17, XT-21, XT-22.

## D84

[Back to index](#index)

Supervisory edge + Spine-leaf + Diverse dual uplink + Streaming platform

**Changed from D83:** Site network: Collapsed core to Spine-leaf; Uplink: One-way transfer to Diverse dual uplink; Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `diverse-uplink` | Two links on different media or carriers with automatic failover and priority for live data. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | any |
| latency | moderate, fast |
| connectivity | reliable, intermittent |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-03: Normal outages of a single link can exceed an off-site deadline under 15 min.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 324 (36 with no flag). **Flags that can apply:** CF-01, CF-02, CF-04, CF-06, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `fast`, connectivity = `reliable`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D85

[Back to index](#index)

Supervisory edge + Spine-leaf + Scheduled or opportunistic sync + Tiered store with batch

**Changed from D84:** Uplink: Diverse dual uplink to Scheduled or opportunistic sync; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `scheduled-sync` | Resumable, idempotent bulk transfer during connection windows, or on controlled removable media. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | any |
| latency | any |
| connectivity | mostly_offline |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-02: Long gaps are normal and a second link cannot create coverage.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 189 (14 with no flag). **Flags that can apply:** CF-01, CF-02, CF-03, CF-06, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `relaxed`, connectivity = `mostly_offline`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-21, XT-22.

## D86

[Back to index](#index)

Supervisory edge + Spine-leaf + One-way transfer + Single store with batch

**Changed from D85:** Uplink: Scheduled or opportunistic sync to One-way transfer; Cloud: Tiered store with batch to Single store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `single-store-batch` | One time-series or analytical store with raw data kept 1 year by default. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | one, few |
| endpoints | very_large |
| data_rate | low |
| latency | relaxed |
| connectivity | one_way |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-99: Small total volume and no reachable short off-site deadline.

**Rows:** 18 (4 with no flag). **Flags that can apply:** CF-01, CF-02, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `low`, latency = `relaxed`, connectivity = `one_way`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-17, XT-21, XT-22.

## D87

[Back to index](#index)

Local advisory edge + Spine-leaf + One-way transfer + Streaming platform

**Changed from D86:** Edge: Supervisory edge to Local advisory edge; Cloud: Single store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `local-advisory-edge` | Reducing edge plus on-site detection and advisories for people, working with the uplink down. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | any |
| latency | moderate, fast |
| connectivity | one_way |
| result_use | local_advisory |
| cost_ops | any |

**Why:**

- Edge, EDGE-02: An output must be produced on site during outages.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 162 (0 with no flag). **Flags that can apply:** CF-05, CF-06, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `fast`, connectivity = `one_way`, result_use = `local_advisory`, cost_ops = `mature`, security = `baseline`. Status: `residual_risk`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-16, XT-17, XT-21, XT-22.

## D88

[Back to index](#index)

Supervisory edge + Collapsed core + One-way transfer + Streaming platform

**Changed from D87:** Edge: Local advisory edge to Supervisory edge; Site network: Spine-leaf to Collapsed core.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `collapsed-core` | Access switches or rings connected to a combined core and distribution layer. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | large |
| data_rate | any |
| latency | moderate, fast |
| connectivity | one_way |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-02: Many access switches or cells need aggregation.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 162 (0 with no flag). **Flags that can apply:** CF-01, CF-02, CF-05, CF-06, CF-07, CF-09.

**Example answers:** sites = `few`, endpoints = `large`, data_rate = `high`, latency = `fast`, connectivity = `one_way`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `residual_risk`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-17, XT-21, XT-22.

## D89

[Back to index](#index)

Supervisory edge + Spine-leaf + One-way transfer + Tiered store with batch

**Changed from D88:** Site network: Collapsed core to Spine-leaf; Cloud: Streaming platform to Tiered store with batch.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `tiered-store-batch` | Hot raw data, warm rollups and cold raw data in an open columnar format. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | any |
| latency | relaxed |
| connectivity | one_way |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-02: More than about 0.1 GB/day per location needs lifecycle tiering.
- Cloud, CLD-03: 11 or more locations can exceed about 1 GB/day in total.

**Rows:** 63 (14 with no flag). **Flags that can apply:** CF-01, CF-02, CF-06, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `relaxed`, connectivity = `one_way`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `ok`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-17, XT-21, XT-22.

## D90

[Back to index](#index)

Supervisory edge + Spine-leaf + One-way transfer + Streaming platform

**Changed from D89:** Cloud: Tiered store with batch to Streaming platform.

| Tier | Pattern | In short |
|---|---|---|
| Edge | `supervisory-edge` | Local advisory edge plus bounded non-safety supervisory requests to the controller. |
| Site network | `spine-leaf` | A routed site-level fabric of at least two spines and multiple leaves. |
| Uplink | `one-way-transfer` | A unidirectional gateway terminates protocols on each side and replicates data outward. |
| Cloud | `streaming-platform` | Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside. |

**Answers that appear in this design** (not every mix of them leads here):

| Question | Answers |
|---|---|
| sites | any |
| endpoints | very_large |
| data_rate | any |
| latency | moderate, fast |
| connectivity | one_way |
| result_use | local_action |
| cost_ops | any |

**Why:**

- Edge, EDGE-01: Automatic requests were explicitly asked for.
- Site network, SN-01: Port and cell count exceed a two-tier core. Traffic volume is not measured by this rule.
- Uplink, UP-01: No return path exists.
- Cloud, CLD-01: An off-site deadline under 15 min needs processing on arrival and the link delivers data live.

**Rows:** 162 (0 with no flag). **Flags that can apply:** CF-01, CF-02, CF-05, CF-06, CF-07, CF-08.

**Example answers:** sites = `few`, endpoints = `very_large`, data_rate = `high`, latency = `fast`, connectivity = `one_way`, result_use = `local_action`, cost_ops = `mature`, security = `segmented`. Status: `residual_risk`. Cross-tier rules: XT-01, XT-02, XT-03, XT-04, XT-05, XT-06, XT-07, XT-08, XT-09, XT-10, XT-11, XT-12, XT-13, XT-16, XT-17, XT-21, XT-22.

## Pattern combinations that never occur

102 combinations are never produced, because the selection rules tie the tiers together (see the consistency checks in the decision framework). For example, a streaming cloud needs a live path and a short off-site deadline, so it never pairs with scheduled sync.

---

[Home](../README.md) | [Reading plan](reading-plan.md) | Previous: [Security](05-security.md) | Next: [ISA-95 levels](07-isa-95-levels.md)
