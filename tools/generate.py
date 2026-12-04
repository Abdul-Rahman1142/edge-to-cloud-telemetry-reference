"""Build the reference documents and the dataset from rules/ruleset.json.

Run from the repository folder:  python tools/generate.py
"""
import csv
from pathlib import Path

from rules import TIERS, all_answers, criteria_keys, evaluate, load_ruleset

ROOT = Path(__file__).resolve().parent.parent
NOTE = "_Generated from `rules/ruleset.json` by `tools/generate.py`. Edit the rules, not this file._\n"
TIER_NAMES = {"edge": "Edge", "site_network": "Site network", "uplink": "Uplink", "cloud": "Cloud"}


# Reading order of the documents, used for the links at the bottom of each page.
PAGES = [
    ("01-decision-framework.md", "Decision framework"),
    ("02-edge.md", "Edge"),
    ("03-networking.md", "Networking"),
    ("04-cloud.md", "Cloud"),
    ("05-security.md", "Security"),
    ("06-all-combinations.md", "All combinations"),
    ("07-isa-95-levels.md", "ISA-95 levels"),
    ("08-worked-example.md", "Worked example"),
]


def navigation(name):
    names = [file for file, _ in PAGES]
    here = names.index(name)
    links = ["[Home](../README.md)", "[Reading plan](reading-plan.md)"]
    if here > 0:
        links.append(f"Previous: [{PAGES[here - 1][1]}]({PAGES[here - 1][0]})")
    if here < len(PAGES) - 1:
        links.append(f"Next: [{PAGES[here + 1][1]}]({PAGES[here + 1][0]})")
    return " | ".join(links)


def write(path, lines):
    name = Path(path).name
    lines = lines + ["", "---", "", navigation(name)]
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")


def cell(text):
    return str(text).replace("|", "\\|")


def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(cell(v) for v in row) + " |" for row in rows]
    return lines + [""]


def condition_text(conditions):
    if not conditions:
        return "anything else"
    return " AND ".join(f"{c['criterion']} = {' or '.join(c['bands'])}" for c in conditions)


def tier_of(ruleset, name):
    return next(t for t in ruleset["tiers"] if t["tier"] == name)


def pattern_names(ruleset):
    return {p["key"]: p["name"] for t in ruleset["tiers"] for p in t["patterns"]}


def decision_framework(rs):
    out = ["# Decision framework", "", NOTE,
           "A few questions about an application give one pattern for each of four tiers "
           "(edge, site network, uplink, cloud), a delivery flavor, and a list of conflicts and risks.", "",
           "## Safety first", "", "### The gate", "", rs["gate"]["question"], "", rs["gate"]["if_yes"], "",
           "### Rules that always hold", ""]
    out += [f"- {s}" for s in rs["safety_invariants"]]
    out += ["", "## The questions", ""]
    for c in rs["criteria"]:
        out += [f"### {c['name']} (`{c['key']}`)", "", c["question"], ""]
        out += table(["Answer", "Meaning"], [[f"`{b['key']}`", b["definition"]] for b in c["bands"]])
    out += ["## How rules are evaluated", ""]
    out += [f"- {s}" for s in rs["rule_semantics"]]
    out += ["", "## Delivery flavor", "", "Operating capability shapes how a design is delivered. "
            "It never changes which pattern is picked.", ""]
    out += table(["Flavor", "When", "Meaning"], [
        [f"`{o['key']}`",
         condition_text(next(r for r in rs["flavor"]["rules"] if r["then"] == o["key"])["when"]),
         o["summary"]] for o in rs["flavor"]["options"]])
    out += ["## Conflicts and risks", "",
            "Row status is the most severe of: " + ", ".join(f"`{s}`" for s in rs["status_severity_order"]) +
            ". `residual_risk` means the design works but can still miss a requirement. "
            "The `..._conflict` statuses mean an answer or the operating capability should change.", ""]
    for c in rs["conflict_rules"]:
        out += [f"### {c['id']} ({c['status']})", "", f"Applies when: {condition_text(c['when'])}.", "",
                c["description"], "", "Ways to resolve it:", ""]
        out += [f"- {o}" for o in c["resolution_options"]] + [""]
    out += ["## Rules across tiers", ""]
    for r in rs["cross_tier_rules"]:
        when = f" (applies when {condition_text(r['when'])})" if r["when"] else ""
        out += [f"- **{r['id']}**{when}: {r['implication']}"]
    out += ["", "## Consistency checks", "",
            "These must hold for every row. The unit tests enforce them.", ""]
    for r in rs["coupling_rules"]:
        picked = ", ".join(f"{s['tier']} = {' or '.join(s['patterns'])}" for s in r["if_selected"])
        out += [f"- **{r['id']}** (if {picked}): {r['rationale']}"]
    out += ["", "## Defaults and limits", "",
            "These choices were assumed. Check them against your own situation.", ""]
    out += table(["Topic", "Default used", "Alternative"],
                 [[d["topic"], d["default"], d["alternative"]] for d in rs["defaults_applied"]])
    write("docs/01-decision-framework.md", out)


def pattern_page(rs, tier_name, path, title, tier_names):
    out = [f"# {title}", "", NOTE]
    for name in tier_names:
        tier = tier_of(rs, name)
        out += [f"## {TIER_NAMES[name]} patterns", ""]
        for p in tier["patterns"]:
            out += [f"### {p['name']} (`{p['key']}`)", "", p["summary"], "", f"**Options:** {p['options']}", ""]
        out += [f"## {TIER_NAMES[name]} selection rules", "", "Read top to bottom. The first match wins.", ""]
        out += table(["Rule", "When", "Pattern", "Why"], [
            [r["id"], condition_text(r["when"]), f"`{r['then']}`", r["rationale"]] for r in tier["rules"]])
    write(path, out)


def security_page(rs):
    out = ["# Security", "", NOTE,
           "You choose the posture. It never selects a pattern. It adds controls to whatever the "
           "other answers selected, and some combinations raise a conflict. Levels are cumulative.", ""]
    for level in rs["security_overlay"]:
        out += [f"## `{level['key']}`", "", f"Basis: {level['basis']}", ""]
        out += table(["Tier", "Controls"], [[TIER_NAMES[t], level[t]] for t in TIERS])
        out += [f"**One-way and offline sites:** {level['one_way_and_offline_exceptions']}", ""]
    write("docs/05-security.md", out)


def build_rows(rs):
    rows = []
    codes = {(c["key"], b["key"]): b["definition"].rsplit("Code ", 1)[1].rstrip(".")
             for c in rs["criteria"] for b in c["bands"]}
    keys = criteria_keys(rs)
    for answers in all_answers(rs):
        design = evaluate(rs, answers)
        rows.append({"id": "_".join(codes[(k, answers[k])] for k in keys),
                     "answers": answers, "design": design})
    return rows


def dataset(rs, rows):
    keys = criteria_keys(rs)
    header = ["id", "ruleset_version"] + keys + TIERS + [f"{t}_rule" for t in TIERS]
    header += ["flavor", "status", "conflicts", "cross_tier_rules"]
    target = ROOT / "data" / "combinations.csv"
    target.parent.mkdir(exist_ok=True)
    with target.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header)
        for row in rows:
            a, d = row["answers"], row["design"]
            writer.writerow([row["id"], rs["version"]] + [a[k] for k in keys]
                            + [d["patterns"][t] for t in TIERS] + [d["rule_ids"][t] for t in TIERS]
                            + [d["flavor"], d["status"], " ".join(d["conflicts"]), " ".join(d["cross_tier"])])


def group_designs(rows):
    """Group rows by their four patterns."""
    groups = {}
    for row in rows:
        key = tuple(row["design"]["patterns"][t] for t in TIERS)
        groups.setdefault(key, []).append(row)
    return groups


def design_order(rs, key):
    """Simplest first: position of each pattern in its tier list."""
    positions = [[p["key"] for p in tier_of(rs, t)["patterns"]].index(k) for t, k in zip(TIERS, key)]
    return (sum(positions), positions)


def combinations_page(rs, rows):
    names = pattern_names(rs)
    groups = group_designs(rows)
    ordered = sorted(groups, key=lambda k: design_order(rs, k))
    keys = criteria_keys(rs)
    total_possible = 1
    for t in TIERS:
        total_possible *= len(tier_of(rs, t)["patterns"])

    out = ["# All combinations", "", NOTE, navigation("06-all-combinations.md"), "",
           f"{len(rows):,} sets of answers lead to {len(ordered)} distinct designs out of {total_possible} "
           "possible pattern combinations. Designs are ordered from simplest to most demanding, so the "
           "document can be read as a course. Every single row is in `data/combinations.csv`.", "",
           "## How to study this", "",
           "1. Read the [decision framework](01-decision-framework.md).",
           "2. Read the pattern pages: [edge](02-edge.md), [networking](03-networking.md), "
           "[cloud](04-cloud.md), then [security](05-security.md).",
           "3. Work through the designs below in order. Each says what changed from the one before.",
           "4. Test yourself: pick answers, predict the design, then check the dataset.", "",
           "## Index", ""]
    index = []
    for number, key in enumerate(ordered, 1):
        index.append([f"[D{number:02}](#d{number:02})"] + [names[k] for k in key])
    out += table(["Design"] + [TIER_NAMES[t] for t in TIERS], index)

    previous = None
    for number, key in enumerate(ordered, 1):
        members = groups[key]
        out += [f"## D{number:02}", "", "[Back to index](#index)", "", " + ".join(names[k] for k in key), ""]
        if previous:
            changed = [f"{TIER_NAMES[t]}: {names[old]} to {names[new]}"
                       for t, old, new in zip(TIERS, previous, key) if old != new]
            out += [f"**Changed from D{number - 1:02}:** " + "; ".join(changed) + ".", ""]
        previous = key

        chosen = []
        for t, k in zip(TIERS, key):
            pattern = next(p for p in tier_of(rs, t)["patterns"] if p["key"] == k)
            chosen.append([TIER_NAMES[t], f"`{k}`", pattern["summary"].split(". ")[0].rstrip(".") + "."])
        out += table(["Tier", "Pattern", "In short"], chosen)

        out += ["**Answers that appear in this design** (not every mix of them leads here):", ""]
        seen = []
        for c in rs["criteria"]:
            if c["role"] == "overlay":
                continue
            values = {m["answers"][c["key"]] for m in members}
            ordered_values = [b["key"] for b in c["bands"] if b["key"] in values]
            text = "any" if len(ordered_values) == len(c["bands"]) else ", ".join(ordered_values)
            seen.append([c["key"], text])
        out += table(["Question", "Answers"], seen)

        why = []
        for t in TIERS:
            fired = sorted({m["design"]["rule_ids"][t] for m in members})
            rules = [r for r in tier_of(rs, t)["rules"] if r["id"] in fired]
            why += [f"- {TIER_NAMES[t]}, {r['id']}: {r['rationale']}" for r in rules]
        out += ["**Why:**", ""] + why + [""]

        flags = sorted({c for m in members for c in m["design"]["conflicts"]})
        clean = sum(1 for m in members if m["design"]["status"] == "ok")
        flag_text = ", ".join(flags) if flags else "none"
        out += [f"**Rows:** {len(members)} ({clean} with no flag). **Flags that can apply:** {flag_text}.", ""]

        example = min(members, key=lambda m: (len(m["design"]["conflicts"]), m["id"]))
        out += ["**Example answers:** " + ", ".join(f"{k} = `{example['answers'][k]}`" for k in keys)
                + f". Status: `{example['design']['status']}`. Cross-tier rules: "
                + ", ".join(example["design"]["cross_tier"]) + ".", ""]

    reached = set(ordered)
    out += ["## Pattern combinations that never occur", "",
            f"{total_possible - len(reached)} combinations are never produced, because the selection rules "
            "tie the tiers together (see the consistency checks in the decision framework). For example, "
            "a streaming cloud needs a live path and a short off-site deadline, so it never pairs with "
            "scheduled sync."]
    write("docs/06-all-combinations.md", out)


def main():
    rs = load_ruleset()
    decision_framework(rs)
    pattern_page(rs, "edge", "docs/02-edge.md", "Edge", ["edge"])
    pattern_page(rs, "network", "docs/03-networking.md", "Networking", ["site_network", "uplink"])
    pattern_page(rs, "cloud", "docs/04-cloud.md", "Cloud", ["cloud"])
    security_page(rs)
    rows = build_rows(rs)
    dataset(rs, rows)
    combinations_page(rs, rows)
    print(f"{len(rows)} rows, {len(group_designs(rows))} distinct designs")


if __name__ == "__main__":
    main()
