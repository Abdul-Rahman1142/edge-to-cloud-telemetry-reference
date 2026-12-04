# Edge-to-Cloud Telemetry Reference

This repository is a vendor-neutral framework for digitalization: getting data from physical assets, across the
network, into storage, analytics and intelligence. Answer a few questions about an application and get a design
for four tiers: edge, site network, uplink and cloud.

## Problem and audience

Telemetry designs are often built around one vendor or one plant, so the reasoning behind them is hard to reuse
or check. Here the choices are written as explicit rules: the same answers always give the same design, and each
choice says why.

It is for engineers who design or review how plant, fleet or equipment data reaches a central platform.

## Status

The rules, documents, dataset and tests exist and run. The thresholds are estimates and have not been validated
on a real installation. There is no questionnaire or user interface yet. All examples are fictional.

## Architecture

![How answers become a design](diagrams/architecture.png)

1. **Safety gate:** protection and safety functions are flagged and left in their certified systems.
2. **Questions:** scale, data rate, deadline, link quality, use of results, operating capability and security.
3. **Rules:** read top to bottom for each tier. The first match wins.
4. **Design:** one pattern each for edge, site network, uplink and cloud, plus a delivery
   flavor: managed, hybrid or self-managed.
5. **Conflicts and risks:** where the answers ask for more than the design or the team can deliver.

Security posture is chosen by you. It adds controls and flags, and never changes a pattern.

### The patterns

Edge, site network and cloud rows run from simplest to most demanding. Uplink patterns are alternatives.

| Tier | 1 | 2 | 3 | 4 | Details |
|---|---|---|---|---|---|
| Edge | Thin | Reducing | Local advisory | Supervisory | [Edge](docs/02-edge.md) |
| Site network | Star | Resilient ring | Collapsed core | Spine-leaf | [Networking](docs/03-networking.md) |
| Uplink | Single | Diverse | Scheduled sync | One-way | [Networking](docs/03-networking.md) |
| Cloud | Single store | Tiered store | Streaming | | [Cloud](docs/04-cloud.md) |

## Repository map

| Path | Contents |
|---|---|
| [`docs/`](docs/reading-plan.md) | Documents numbered `01` to `08`, plus the reading plan |
| `diagrams/` | draw.io sources, each with a PNG |
| `rules/ruleset.json` | The single source of truth for every rule |
| `tools/` | `rules.py` makes a design, `generate.py` builds documents `01` to `06` |
| `data/combinations.csv` | One row for every set of answers |
| `tests/` | Checks that the rules stay complete and consistent |

To change a rule, edit `rules/ruleset.json`, then run both commands:

```powershell
python tools/generate.py
```

```powershell
python -m unittest discover tests
```

Python 3 only, no extra packages.

## Key design decisions and limits

**Vendor-neutral.** Patterns and protocols are named. Products are not.

**Not a safety design.** The data path never writes to protection or safety functions. The only write allowed is a
bounded, non-safety request that the controller itself enforces.

**Rules over judgement.** A design can be traced to rule IDs. The price is that thresholds are sharp, so check
cases close to a boundary by hand.

**Standards are cited, not reproduced.** Check clause and edition before relying on them.

## See also

Start with the [reading plan](docs/reading-plan.md), or jump to the [worked example](docs/08-worked-example.md).
