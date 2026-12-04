# Cloud

_Generated from `rules/ruleset.json` by `tools/generate.py`. Edit the rules, not this file._

## Cloud patterns

### Single store with batch (`single-store-batch`)

One time-series or analytical store with raw data kept 1 year by default. Rollups and analytics run on a schedule or when data arrives. With a reachable deadline, schedule period plus run time fits inside it; when CF-03 fires, processing runs on each upload.

**Options:** Public, private or on-premises platform; ingestion contract and signal registry.

### Tiered store with batch (`tiered-store-batch`)

Hot raw data, warm rollups and cold raw data in an open columnar format. Batch handles rollups, tier moves, late data and training.

**Options:** Retention defaults in XT-10.

### Streaming platform (`streaming-platform`)

Durable partitioned log and event-time stream processing for off-site detection and notification, with batch alongside.

**Options:** Storage tiers are enabled for data_rate mid or high, or many locations; otherwise one store.

## Cloud selection rules

Read top to bottom. The first match wins.

| Rule | When | Pattern | Why |
|---|---|---|---|
| CLD-01 | latency = moderate or fast AND connectivity = reliable or intermittent or one_way | `streaming-platform` | An off-site deadline under 15 min needs processing on arrival and the link delivers data live. |
| CLD-02 | data_rate = mid or high | `tiered-store-batch` | More than about 0.1 GB/day per location needs lifecycle tiering. |
| CLD-03 | sites = many | `tiered-store-batch` | 11 or more locations can exceed about 1 GB/day in total. |
| CLD-99 | anything else | `single-store-batch` | Small total volume and no reachable short off-site deadline. |


---

[Home](../README.md) | [Reading plan](reading-plan.md) | Previous: [Networking](03-networking.md) | Next: [Security](05-security.md)
