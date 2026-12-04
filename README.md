# edge-to-cloud-telemetry-reference

A reference framework for digitalization: getting data from physical assets, across the network, into storage,
analytics and intelligence. Answer a few questions and get a design for four tiers: edge, site network,
uplink and cloud.

It is generic and vendor-neutral. All examples are fictional and use synthetic numbers.

## Start here

1. [Decision framework](docs/decision-framework.md): safety gate, questions, rules and conflicts.
2. Patterns: [edge](docs/patterns/edge.md), [networking](docs/patterns/networking.md), [cloud](docs/patterns/cloud.md).
3. [Security](docs/security.md): a posture you choose, applied on top of the design.
4. [All combinations](docs/combinations.md): every distinct design, ordered as a course.
5. [Worked example](examples/spine-leaf-telemetry-example.md): turbomachinery on a spine-leaf site network.

## How it is built

| Path | Contents |
|---|---|
| `rules/ruleset.json` | The single source of truth for every rule |
| `rules.py` | Turns a set of answers into a design |
| `generate.py` | Builds the documents in `docs/` and the dataset |
| `data/combinations.csv` | One row per set of answers |
| `tests/` | Checks that the rules stay complete and consistent |

```powershell
python generate.py
```

```powershell
python -m unittest discover tests
```

Python 3 only, no extra packages. Change `rules/ruleset.json`, run both commands, then commit.

## Limits

- Thresholds such as endpoint counts and data rate bands are estimates. Check them for your own case.
- This is not a safety design. Protection and safety functions stay in certified systems.
- Standards are named for orientation. Check clause and edition before relying on them.
