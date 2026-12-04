"""Load the rule table and turn a set of answers into a design."""
import json
from itertools import product
from pathlib import Path

RULESET_PATH = Path(__file__).resolve().parent.parent / "rules" / "ruleset.json"
TIERS = ["edge", "site_network", "uplink", "cloud"]

# Values used when the optional parameters are not given.
DEFAULT_PARAMETERS = {
    "deadline_value_s": None,   # off-site deadline in seconds, only if 15 min or more
    "onward_link": "up",        # "up" or "windowed" (one-way sites only)
    "outage_s": None,           # one-way outage, or longest onward window gap
    "g_max_s": None,            # design maximum gap, if longer than the default
}


def load_ruleset():
    return json.loads(RULESET_PATH.read_text(encoding="utf-8"))


def criteria_keys(ruleset, include_security=True):
    return [c["key"] for c in ruleset["criteria"]
            if include_security or c["role"] != "overlay"]


def all_answers(ruleset, include_security=True):
    """Every possible combination of answers, as a list of dictionaries."""
    keys = criteria_keys(ruleset, include_security)
    bands = {c["key"]: [b["key"] for b in c["bands"]] for c in ruleset["criteria"]}
    # product() gives every way of picking one band from each list.
    return [dict(zip(keys, combo)) for combo in product(*(bands[k] for k in keys))]


def matches(conditions, answers):
    """True when every condition holds. An empty list always holds."""
    return all(answers.get(c["criterion"]) in c["bands"] for c in conditions)


def first_match(rules, answers):
    for rule in rules:
        if matches(rule["when"], answers):
            return rule
    raise ValueError(f"No rule matches {answers}")


def outage_bound_s(answers, parameters):
    """Longest normal outage, used to check long off-site deadlines."""
    link = answers["connectivity"]
    g_max = parameters["g_max_s"]
    if link == "reliable":
        return 3600
    if link == "intermittent":
        return 86400
    if link == "mostly_offline":
        return g_max or 30 * 86400
    if parameters["onward_link"] == "windowed":
        return parameters["outage_s"] or g_max or 86400
    return parameters["outage_s"] or 3600


def parameter_holds(name, answers, parameters):
    if name == "onward_link_windowed":
        return parameters["onward_link"] == "windowed"
    if name == "deadline_shorter_than_outage":
        deadline = parameters["deadline_value_s"]
        return deadline is not None and deadline < outage_bound_s(answers, parameters)
    raise ValueError(f"Unknown parameter condition: {name}")


def fired_conflicts(ruleset, answers, parameters):
    fired = []
    for conflict in ruleset["conflict_rules"]:
        if not matches(conflict["when"], answers):
            continue
        name = conflict.get("parameter")
        if name and not parameter_holds(name, answers, parameters):
            continue
        fired.append(conflict)
    return fired


def evaluate(ruleset, answers, parameters=None):
    """Return the design for one set of answers (all questions, security included)."""
    settings = dict(DEFAULT_PARAMETERS)
    settings.update(parameters or {})

    design = {"patterns": {}, "rule_ids": {}}
    for tier in ruleset["tiers"]:
        rule = first_match(tier["rules"], answers)
        design["patterns"][tier["tier"]] = rule["then"]
        design["rule_ids"][tier["tier"]] = rule["id"]

    flavor = first_match(ruleset["flavor"]["rules"], answers)
    design["flavor"] = flavor["then"]

    conflicts = fired_conflicts(ruleset, answers, settings)
    design["conflicts"] = [c["id"] for c in conflicts]
    statuses = [c["status"] for c in conflicts] + ["ok"]
    # The status list in the rule table is ordered from most to least severe.
    design["status"] = min(statuses, key=ruleset["status_severity_order"].index)

    design["cross_tier"] = [
        r["id"] for r in ruleset["cross_tier_rules"]
        if matches(r["when"], answers) and not r["implication"].startswith("Only if ")
    ]
    return design


def coupling_violations(ruleset, answers, patterns):
    """Coupling rules are checks on the rule table itself. This list should be empty."""
    violations = []
    for rule in ruleset["coupling_rules"]:
        applies = all(patterns[s["tier"]] in s["patterns"] for s in rule["if_selected"])
        if not applies:
            continue
        criteria_ok = matches(rule["requires_criteria"], answers)
        patterns_ok = all(patterns[r["tier"]] in r["patterns"] for r in rule["requires_patterns"])
        if not (criteria_ok and patterns_ok):
            violations.append(rule["id"])
    return violations
