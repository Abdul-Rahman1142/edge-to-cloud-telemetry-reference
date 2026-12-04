# Decision framework

_Generated from `rules/ruleset.json` by `tools/generate.py`. Edit the rules, not this file._

A few questions about an application give one pattern for each of four tiers (edge, site network, uplink, cloud), a delivery flavor, and a list of conflicts and risks.

## Safety first

### The gate

Asked first: is any function you want this system to perform a safety, protection, trip or interlock function (machinery protection, safety instrumented function, protective relaying or an equivalent regulatory protection function)?

Flag each such function out of scope in scope_flags. Only the protective action is left out: it stays in the certified control, protection or safety system. Read-only monitoring of its events and states is a remaining function. It counts in all eight questions (data rate, off-site deadline, result use and the rest), with result use for that function capped at local_advisory. Acquisition from a safety or protection system is read-only, enforced at the source or by hardware, on a path separate from any supervisory write flow, with no write, bypass, reset or setting path. Then continue with the questions for all remaining functions. The gate is not a criterion and never selects a pattern.

### Rules that always hold

- Safety, protection, trip and interlock functions are never a pattern output and are never written to, bypassed, reset or reconfigured. Standard families include functional safety (IEC 61508, IEC 61511), machinery safety (ISO 13849, IEC 62061) and domain equivalents.
- Fieldbus, I/O and control networks are existing and outside the pattern output. Any change to them follows control-system change management.
- Fail passive, every row: losing any part of the added digitalization path (edge, added network, uplink or cloud) leaves protection unchanged and monitoring paths with no effect on control. For the write path, loss means the controller reverts to the defined local fallback within the expiry time.
- No safeguard credit: no edge or cloud output counts as a protection layer in the site risk assessment.
- Edge and cloud outputs are advisory. Promoting one to an alarm requires the site alarm-management process (ISA-18.2 / IEC 62682).
- Advisory and monitoring paths never write to control equipment, including controller, HMI and SCADA tags. Acquisition flows are read-only. On-site display uses a separate read path.
- The only permitted write is a bounded non-safety supervisory request (setpoint or mode) from the on-site supervisory edge to the controller (PLC). The controller enforces limits, rate of change, mode, permissives, expiry, watchdog and fallback.
- The write flow reaches only a dedicated request block with an enumerated list of non-safety setpoints and modes. Limits, permissives, watchdog and expiry settings are not writable over it. No engineering, program, download, stop or force access. The target is never a safety logic solver or protection device.
- Every request is held only while renewed, timed by the controller's own timer. One-shot or latching commands (start, stop, open, close, reset, acknowledge) are excluded.
- The central platform never sends setpoints or commands.
- A write path is built only for the locations and PLCs that have a declared, enumerated supervisory request. One location asking for local action gives no other location a write path.

## The questions

### Locations (`sites`)

How many locations send data? A location is a fixed site or mobile asset with its own uplink boundary. Robots sharing one site Wi-Fi are one location. Areas of one plant sharing an uplink are one location. Buildings with separate uplinks are separate locations.

| Answer | Meaning |
|---|---|
| `one` | Exactly 1 location. Code SIT-ONE. |
| `few` | 2 to 10 locations. Code SIT-FEW. |
| `many` | 11 or more locations. Code SIT-MNY. |

### Network endpoints per location (`endpoints`)

At this location (largest in its class), how many devices need a wired switch port on the network this system adds or uses for digitalization and supervisory traffic, including planned growth? Count gateways, networked instruments, servers, HMIs, directly attached controllers and wireless access points. Do not count individual radio clients, or devices on existing fieldbus, I/O or control networks behind a gateway or cell boundary device (that device counts as one). If locations fall in different bands, answer one row per location class.

| Answer | Meaning |
|---|---|
| `small` | Up to 200 endpoints. Code EPT-SML. |
| `large` | 201 to 2,000 endpoints. Code EPT-LRG. |
| `very_large` | More than 2,000 endpoints. Code EPT-VLG. |

### Raw data rate per location (`data_rate`)

For every location (take the highest resulting band): what is the sustained on-wire rate, and what share of link capacity is it? Estimate rate = series x samples per second x 16 bytes x 8 x 2 (overhead factor, assuming batched messages), or measure it. For windowed or media transfer, capacity = the maximum volume that CAN be transferred in one window or shipment, divided by the time between windows or shipments. Do not use the volume you happen to produce. Example: a site produces 1 kbit/s and its daily window can move 1 GB, so capacity is about 93 kbit/s, the share is about 1% and the band is low.

| Answer | Meaning |
|---|---|
| `low` | Under 10 kbit/s (about 0.1 GB/day or less), for example up to about 35 series at 1 Hz or about 2,000 series once per minute. Also at most 50% of link capacity. Code DAT-LOW. |
| `mid` | 10 kbit/s up to but not including 1 Mbit/s, and at most 50% of link capacity. Code DAT-MID. |
| `high` | 1 Mbit/s or more (waveforms, audio, video), OR more than 50% of the smallest sustained capacity among the location's links, including any backup link. The highest band reached wins. Code DAT-HGH. |

### Off-site deadline (`latency`)

What is the shortest allowed time, anywhere in the system, from an event at an asset until an output reaches an OFF-SITE person or system? Answer relaxed if there is no off-site deadline. A live dashboard has no deadline unless someone must act on it within a time. On-site timing is not asked here. If there is a deadline of 15 min or more, also record it as the parameter deadline_value.

| Answer | Meaning |
|---|---|
| `relaxed` | 15 min or more, or none. Code LAT-RLX. |
| `moderate` | 5 s up to but not including 15 min. Code LAT-MOD. |
| `fast` | Under 5 s. Code LAT-FST. |

### Uplink availability and direction (`connectivity`)

Without any redundancy you might add, how available is this location's link to the central platform, and can data return over it? A normal outage is the 95th percentile outage duration over 12 months (estimate it for a new site). If locations fall in different bands, answer one row per location class.

| Answer | Meaning |
|---|---|
| `reliable` | Two-way, available at least 99.9% of the time, normal outage under 1 h. Design maximum gap G_max = 24 h. Code CON-REL. |
| `intermittent` | Two-way and normally connected, with normal outage of 1 h to 24 h, or availability below 99.9% with normal outage up to 24 h. G_max = 24 h. Code CON-INT. |
| `mostly_offline` | Normal outage over 24 h, connection only in scheduled windows, or air-gapped with transfer on removable media. G_max is stated by the operator, default 30 days. Code CON-MOF. |
| `one_way` | Hardware-enforced one-way link (data diode or unidirectional gateway), normally up. Takes precedence over the other bands. Availability and G_max cover the whole path to the central platform, including the onward link behind the receive side. G_max = 24 h unless a longer one is stated. If the onward link is windowed, set the parameter onward_link = windowed. Code CON-OWY. |

### How results are used (`result_use`)

What is the most demanding thing the system must do with its results at any location? Leave out only the protective action of functions flagged by the gate; their read-only monitoring counts, up to local_advisory.

| Answer | Meaning |
|---|---|
| `remote_insight` | Nothing has to be produced on site while the uplink is down. Code USE-INS. |
| `local_advisory` | At least one alert or indication for people must be produced on site, also while the uplink is down. It never writes to control equipment. Showing a value by writing an HMI or SCADA tag is not allowed. Code USE-ADV. |
| `local_action` | The system sends bounded, non-safety setpoint or mode requests that the controller enforces with limits, expiry and fallback. Code USE-ACT. |

### Operating capability (`cost_ops`)

Who operates this system and responds when it fails, and with what budget? Choose the highest band whose conditions are ALL met.

| Answer | Meaning |
|---|---|
| `lean` | Anything that does not meet moderate: nobody dedicated, or under 0.25 FTE. Everything is bought as a service or packaged product. Code OPS-LEA. |
| `moderate` | At least 0.25 FTE or a support contract, business-hours response, and some budget for dedicated infrastructure. Code OPS-MOD. |
| `mature` | A dedicated team of 2 FTE or more (in-house or contracted), 24/7 on-call, change management, and its own infrastructure budget. Code OPS-MAT. |

### Security posture (`security`)

Which attacker must the system resist? You choose the target. Levels are cumulative.

| Answer | Meaning |
|---|---|
| `baseline` | Casual or accidental misuse. By framework convention about IEC 62443 SL-T 1. Code SEC-BAS. |
| `segmented` | Also intentional attack with simple means, using zones, conduits and a site DMZ. About SL-T 2. Code SEC-SEG. |
| `zero_trust` | Also sophisticated attackers with moderate resources and control-system skills, using per-device identity and continuous verification. About SL-T 3. Code SEC-ZTR. |

## How rules are evaluated

- Ask the gate first, then the eight questions.
- Each tier (edge, site_network, uplink, cloud) and the flavor use first match in listed order. Later rules are ignored.
- Conditions in one rule are AND. Bands inside one condition are OR. An empty condition list always matches.
- Every tier and the flavor end with a catch-all, so each row gets exactly one pattern per tier and one flavor.
- Multiple locations: data_rate is evaluated for every location and the highest band is taken. latency is the shortest off-site deadline anywhere. result_use is answered per location. Derived volume sums all locations.
- If locations fall in different endpoints, connectivity or result_use bands, run one row per location class (same endpoints, connectivity and result_use) and compose them. sites stays the total number of locations; latency stays system-wide; data_rate is the highest band within the class. edge, site_network and uplink apply to their class. The shared cloud tier takes the most demanding result in the order single-store-batch, tiered-store-batch, streaming-platform, keeps tiers if any class row needs them, and is sized for all locations. Coupling rules are checked per row, not on the composition.
- Conflict rules are all evaluated. Every one that fires is listed. A conflict with a parameter condition fires only when that parameter condition holds. Conflicts never change a selected pattern.
- Row status is the most severe of: design_blocked (a failed uplink_fit check from XT-01) and the statuses of all fired conflicts; otherwise ok. design_blocked is also recorded in its own field with a reason, so other conflicts stay visible.
- Coupling rules are post-checks. When a listed pattern is selected, every requires_criteria condition and requires_patterns entry must hold. A failure is a defect in the rule table.
- Cross-tier rules apply when their 'when' matches. 'when' names only criteria. A rule that depends on a declared parameter has an empty 'when' and its implication starts with 'Only if <parameter> = <value>'; otherwise it fills nothing. 'sets' names the record fields the rule fills.
- The security answer is used only by the overlay and conflict rules, never by selection, flavor or coupling rules.
- Ordinal criteria list bands from least to most demanding. Nominal criteria have no up or down.
- Trace, edge: result_use = local_advisory with data_rate = high stops at EDGE-02 (local-advisory-edge), so EDGE-03 is not reached.
- Trace, site_network: endpoints = small with remote_insight and latency = fast skips SN-01 to SN-03 and stops at SN-04 (resilient-ring).
- Trace, uplink: connectivity = intermittent with latency = relaxed skips UP-01 to UP-03 and stops at UP-99 (single-uplink).
- Trace, cloud: latency = relaxed with data_rate = high skips CLD-01 and stops at CLD-02 (tiered-store-batch).

## Delivery flavor

Operating capability shapes how a design is delivered. It never changes which pattern is picked.

| Flavor | When | Meaning |
|---|---|---|
| `managed` | cost_ops = lean | Everything bought as a service or packaged, supported product, including platform, gateways, fleet management, site network support and uplink. |
| `hybrid` | cost_ops = moderate | Managed central platform. The operator runs gateways, site network and boundary, with staged updates in business hours. |
| `self-managed` | anything else | The operator may run any component, including a private platform, PKI and fleet tooling. Managed options remain allowed. |

## Conflicts and risks

Row status is the most severe of: `design_blocked`, `requirement_conflict`, `security_conflict`, `capability_conflict`, `residual_risk`, `ok`. `residual_risk` means the design works but can still miss a requirement. The `..._conflict` statuses mean an answer or the operating capability should change.

### CF-01 (capability_conflict)

Applies when: result_use = local_action AND cost_ops = lean or moderate.

A write path needs change management and accountable 24/7 response. Required: supervisory-edge. Most capable feasible: local-advisory-edge.

Ways to resolve it:

- Set cost_ops to mature, in-house or contracted: supervisory-edge stands.
- Set result_use to local_advisory: local-advisory-edge.

### CF-02 (security_conflict)

Applies when: result_use = local_action AND security = baseline.

A write path into a control zone with no zones or conduits defined.

Ways to resolve it:

- Set security to segmented: supervisory-edge behind a declared conduit.
- Set result_use to local_advisory: no write path.
- Keep baseline and accept the risk only with all of these added controls: a dedicated edge interface to the controller; a switch ACL or firewall that lets the controller's request interface be reached only from the one declared edge address over that conduit; no inbound connections to the edge from the uplink side; a local disable switch for the write path; and a named owner who signs the accepted risk. The status stays.

### CF-03 (requirement_conflict)

Applies when: latency = moderate or fast AND connectivity = mostly_offline.

The off-site deadline cannot be met over a link that is normally down for long periods. The design shows scheduled-sync with a batch cloud pattern.

Ways to resolve it:

- Set latency to relaxed.
- If the time-critical user can be on site, set result_use to at least local_advisory and latency to relaxed: local-advisory-edge or higher.
- Improve the link and re-answer connectivity.

### CF-04 (residual_risk)

Applies when: latency = moderate or fast AND connectivity = intermittent.

Two links reduce but do not remove the chance that the off-site deadline is missed.

Ways to resolve it:

- Accept and report deadline misses.
- Set latency to relaxed: single-uplink.
- Move the time-critical output on site (at least local_advisory) and set latency to relaxed.
- Improve the link to meet the reliable band.

### CF-05 (residual_risk)

Applies when: latency = moderate or fast AND connectivity = one_way.

The one-way pattern has no second path or acknowledgement across the boundary, so an outage or loss can miss the deadline.

Ways to resolve it:

- Accept and report deadline misses and sequence gaps.
- Engineer a redundant one-way path and record it as a deviation.
- Set latency to relaxed.

### CF-06 (capability_conflict)

Applies when: sites = many AND result_use = local_advisory or local_action AND cost_ops = lean.

11 or more locations running detection logic need fleet management with staged rollout and rollback.

Ways to resolve it:

- Buy managed fleet management and accept its run cost; record the acceptance.
- Set cost_ops to moderate.
- Set result_use to remote_insight: thin-edge or reducing-edge.

### CF-07 (security_conflict)

Applies when: security = zero_trust AND connectivity = mostly_offline or one_way AND cost_ops = lean.

Zero-trust without live central services needs local certificate, policy and time services that nobody is staffed to run.

Ways to resolve it:

- Set cost_ops to moderate.
- Set security to segmented.
- Improve connectivity to reliable or intermittent.

### CF-08 (capability_conflict)

Applies when: endpoints = very_large AND cost_ops = lean or moderate.

A spine-leaf fabric needs a dedicated network team.

Ways to resolve it:

- Set cost_ops to mature, in-house or contracted.
- Reduce the devices on the network this system uses, for example keep field devices behind cell gateways that count as one endpoint each, and re-answer endpoints.

### CF-09 (capability_conflict)

Applies when: endpoints = large AND cost_ops = lean.

A collapsed core needs at least part-time network operation.

Ways to resolve it:

- Set cost_ops to moderate, for example through a support contract.
- Reduce the endpoints in scope to the small band if the design really can be separated.

### CF-10 (requirement_conflict)

Applies when: latency = moderate or fast AND connectivity = one_way.

Only if onward_link = windowed: the link behind the diode is up only in windows, so the off-site deadline cannot be met. The receive-side node holds data between windows.

Ways to resolve it:

- Set latency to relaxed.
- Move the time-critical output on site (at least local_advisory) and set latency to relaxed.
- Make the onward link normally up and set onward_link = up.

### CF-11 (residual_risk)

Applies when: latency = relaxed AND connectivity = reliable or intermittent or mostly_offline or one_way.

Only if deadline_value is stated and is shorter than the outage bound: reliable 1 h, intermittent 24 h, mostly_offline G_max, one_way the stated whole-path normal outage (default 1 h). When onward_link = windowed, the bound is the longest gap between onward windows as stated by the operator, or G_max if not stated. Buffered data can arrive after the deadline.

Ways to resolve it:

- Accept and report deadline misses.
- Improve the link and re-answer connectivity.
- Lengthen the deadline.
- Move the time-critical output on site (at least local_advisory) and remove the off-site deadline.

## Rules across tiers

- **XT-01**: Rates are in bit/s. r = operator-supplied post-reduction rate per location; if none, the raw sizing value, with no assumed reduction factor. For low and mid it is an upper bound. For high it is an assumed sizing value, not an upper bound, so measure or supply r. Raw sizing value: operator number, else low 10 kbit/s, mid 1 Mbit/s, high 10 Mbit/s. C = smallest sustained capacity among the location's links, backup included (windowed or media: maximum transferable volume per window divided by time between windows). uplink_fit = pass if r <= 0.5 x C, fail otherwise, not_evaluated if C is not given. fail sets design_blocked with its reason; it never silently changes a pattern. After choosing any added link (for example a backup for diverse-uplink), re-check data_rate against its capacity and re-run the row, or increase the capacity.
- **XT-02**: Buffer bytes >= r x G_max x 2 / 8 (G_max in seconds), on every row. Two-way continuous links: drain_time = r x O / (C - r), with outage O defaulting to G_max; it should be shorter than the typical time between outages. If C is missing: not_evaluated. If C <= r: never drains. Windowed or media links: do not use that formula; backlog bits = r x time between windows, transfer time = backlog / in-window rate, which must not exceed the window length (for media, backlog must fit one shipment). peak_ingest (bit/s) = sum over all locations of C, using 2 x r where C is missing (all draining together). volume (bytes/day) = sum over all locations of r x 86,400 / 8. Sizing location count when not given: one 1, few 10, many 100.
- **XT-03**: UTC source time and separate ingestion time; idempotent writes keyed by asset, signal, event time, with edge sequence number; late data accepted for at least G_max and rollups recomputed; live data first, backlog rate-capped; replayed data flagged historical and not raised as live notifications; implausible timestamps quarantined; gaps stay gaps.
- **XT-04**: Timestamp at source from a site-local time source. Carry time quality and value quality end to end. Field devices do not take time directly from the internet.
- **XT-05** (applies when connectivity = mostly_offline or one_way): Use a local time reference with battery-backed clock and send synchronization status with the data.
- **XT-06**: The acquisition flow is read-only, enforced at the source or conduit. It is logically separate from any supervisory write flow (XT-13). State a polling-load cap per controller; rate-limit telemetry and mark it below control traffic. Remote access does not share the telemetry conduit.
- **XT-07**: Fieldbus, I/O and real-time control networks are existing, stay in their cell/area (ISA-95 levels 0 to 2) and are outside the pattern output. site_network covers only what carries digitalization and supervisory traffic. Any change to a cell network follows control-system change management, and the network fail-passive statement applies to the added network. Collectors attach at the cell boundary, or on a non-ring port, or through the redundancy protocol's attachment device. Only IP protocols cross to site level (level 3). Control L2 is never stretched across locations.
- **XT-08**: Buffer survives power loss; data lost through edge failure is detected and reported. A central platform outage is treated like an uplink outage. On one-way rows it is absorbed by the receive-side node, because the edge cannot see it.
- **XT-09**: Monitor heartbeat, gaps, buffer fill and end-to-end latency against the deadline. Keep a versioned signal registry (asset, signal ID, unit, type, rate, time source, tenant, validity). Data records the registry version, and mismatches after offline periods are reconciled; unknown signals are quarantined.
- **XT-10**: Any one-store design (single-store-batch, or streaming-platform without tiers): raw 1 year. Any tiered design (tiered-store-batch, or streaming-platform with tiers): hot raw 30 days; warm rollups (count, min, max, sum, first, last) 2 years; cold raw at acquired resolution at least as long as the training window, minimum 1 year; event windows kept raw.
- **XT-11** (applies when result_use = local_advisory or local_action): Record each on-site deadline and size edge compute, storage and local network to meet it with the uplink down. Show edge health to the on-site user so a dead advisory node is noticed. State whether a redundant edge node is needed.
- **XT-12** (applies when result_use = local_advisory or local_action): Central to edge traffic is only versioned, signed rules, models and configuration, validated and approved locally with rollback. Each edge advisory records artifact version and inputs. Delivery is site-initiated pull, or signed media for one-way and air-gapped locations.
- **XT-13** (applies when result_use = local_action): Only for locations and PLCs with a declared supervisory request. Two logical flows: read-only acquisition (XT-06) and one separate write flow over a declared conduit with its own credential. The write flow reaches only a dedicated request block with an enumerated list of non-safety setpoints and modes; limits, permissives, watchdog and expiry settings are not writable over it; no engineering, program or force access; never a safety logic solver or protection device. Enforce by controller access control or a protocol-aware filter, authenticated where supported, and log rejected requests. The controller enforces limits, rate, mode and permissives. Every setpoint or mode request is held only while renewed; on expiry or watchdog loss, timed by the controller's own timer, the PLC reverts to a defined local setpoint and mode. One-shot or latching commands (start, stop, open, close, reset, acknowledge) are excluded. The edge sends no request based on stale, replayed or bad-quality inputs. The operator can override. The loop works with the uplink down. Each write path is under change management and has a negative test.
- **XT-14**: Only if learned_detection = yes: add raw retention covering the training window, a model registry, staged rollout, shared feature definitions and confirmed events (such as faults, failures or trips) to score results.
- **XT-15**: Only if phase_correlation = yes: add PTP with hardware timestamping across the devices to be correlated.
- **XT-16**: Updates are signed, atomic and recoverable. One location: scripted. Few: central configuration, staged. Many: fleet management with canary and automatic rollback.
- **XT-17** (applies when connectivity = one_way): No acknowledgement, pull, tunnel or online certificate renewal crosses the boundary. The edge keeps a ring buffer covering G_max and deletes by age. A receive-side store-and-forward node holds at least r x G_max x 2 / 8 bytes (cover the longest onward window gap if longer) and deletes only after the platform acknowledges, over TLS or IPsec under the normal uplink controls. Report sequence gaps. Use local certificate and time services and signed media inbound under change management.
- **XT-18**: Only if tenancy = multi: tenant ID on every record; tenant-scoped access to all tiers, backups and training sets; no network paths between tenants.
- **XT-19**: Only if residency = restricted: data and backups stay in allowed locations.
- **XT-20**: Only if regional_resilience = yes: add a second failure domain inside the allowed jurisdiction; record an unmet requirement if none exists.
- **XT-21**: Report quantities without currency: messages per day, hot and cold GB-month, query compute hours, always-on processing units, egress GB. The operator multiplies each by their own price and adds site equipment and labour.
- **XT-22**: Acquisition sits at the cell boundary. Thin, reducing and advisory processing sits at level 3, or in the cell/area where an on-site deadline needs it. The supervisory function sits in the same cell/area zone as its PLC, one per cell, and never writes across cells. A node in a control zone never terminates an off-site session itself: a separate boundary device or relay does, at every security posture (on one-way rows, the unidirectional gateway).

## Consistency checks

These must hold for every row. The unit tests enforce them.

- **CP-01** (if edge = supervisory-edge): Write capability only on explicit request.
- **CP-02** (if edge = local-advisory-edge): Local detection only for on-site outputs.
- **CP-03** (if edge = thin-edge): Forward-only needs raw data that fits.
- **CP-04** (if edge = reducing-edge): Reduction alone is driven by data rate.
- **CP-05** (if site_network = spine-leaf): Fabric only at very large scale.
- **CP-06** (if site_network = collapsed-core): Aggregation layer for large locations.
- **CP-07** (if site_network = resilient-ring): Ring is the small-location availability pattern. The condition 'local result_use OR off-site deadline under 15 min' cannot be written with AND-only rules, so a unit test checks it.
- **CP-08** (if site_network = star): No redundancy only where no on-site output or short off-site deadline depends on it.
- **CP-09** (if uplink = one-way-transfer): Only for a declared one-way boundary.
- **CP-10** (if uplink = scheduled-sync): A batch path feeds a batch platform.
- **CP-11** (if uplink = diverse-uplink): Redundancy serves a short off-site deadline and is not placed behind a non-redundant star.
- **CP-12** (if uplink = single-uplink): One link only without a short off-site deadline.
- **CP-13** (if cloud = streaming-platform): Streaming needs a deadline and a live path.
- **CP-14** (if cloud = single-store-batch): One untiered store only for small volume.

## Defaults and limits

These choices were assumed. Check them against your own situation.

| Topic | Default used | Alternative |
|---|---|---|
| Availability need for the site network | Derived from result_use and the off-site deadline: local outputs or a deadline under 15 min need single-failure tolerance. No extra question. | A separate site availability question. |
| Endpoint bands and counting | Up to 200, 201 to 2,000, over 2,000 (framework estimates). Count wired ports including access points and gateways, not radio clients or devices behind gateways. | Count every radio client, other thresholds, or a port and bandwidth calculation. |
| Off-site deadline assurance | Any deadline under 15 min on a two-way live link gets diverse-uplink; longer stated deadlines are checked by CF-11 through the deadline_value parameter. | Add a fourth latency band, or a percentage-of-time target. |
| Diode onward link | Assumed normally up; a windowed one is declared with onward_link and flagged by CF-10 when the deadline is short. | A separate connectivity band. |
| Origin of supervisory requests | Only the on-site edge; the central platform never writes. | Central requests relayed through the edge with the same controller checks. |
| Write authority conflicts | Supervisory writes with lean or moderate capability, or baseline security, are flagged. | Allow moderate capability with a documented on-call arrangement. |
| Large network capability | Collapsed core conflicts with lean; spine-leaf conflicts with lean and moderate. | Treat a managed network service as sufficient and drop these conflicts. |
| Spine-leaf selection | Endpoint count alone; a routed three-tier design is a recorded deviation. | A declared east-west traffic parameter. |
| Edge spectrum | Four cumulative rungs. | Three rungs with reduction as a thin-edge parameter. |
| Multi-location topology | Direct to platform per location. | Hub-and-spoke or SD-WAN by default. |
| Multi-location answers | Highest data_rate and shortest deadline; one row per differing endpoints, connectivity or result_use class. | One answer at the strictest location. |
| Tenancy and region | Declared parameters that never select a pattern; single tenant, no restriction in generated rows. | New criteria, or exclude multi-tenant from this version. |
| Detection and time precision | Deterministic limits and no phase correlation unless declared. | Add criteria for learned detection and time accuracy. |
| Scale inputs | Locations and raw data rate, with default retention. | Add a retention question. |
| Cost/ops | One capability band, highest band fully met, shaping flavor and conflicts only. | Split into staff and budget. |
| Security grounding | Three cumulative bands mapped by convention to SL-T 1 to 3; SL-T 4 answers zero_trust with a limitation note. | Four SL-T levels, or a separate cloud control baseline. |
| One-way and air-gapped | Handled as connectivity bands. | A separate permitted-flow question. |
| Capability shortfall output | Show the required pattern plus the conflict. | Report only, or downgrade and mark degraded. |
| Intelligence stage | Fixed and documented, placed centrally. | Operator chooses a target intelligence level. |
| Mixed-posture fleets | One posture per row; mixed fleets composed from rows, shared parts taking the posture of the zones merged into them. | One answer at the strictest location. |
| Sizing values | Band upper bound; open bands: endpoints 10,000, data rate 10 Mbit/s, locations 100; no assumed reduction factor; operator numbers override. | Require numeric inputs. |
| On-wire estimate | 16 bytes per sample and overhead factor 2 (estimates). | Require a measured rate. |
| Run cost | Driver quantities without currency. | Priced estimate with dated assumptions. |
| Status order | design_blocked, requirement, security, capability, residual risk, ok; scope flags are recorded separately. | Rank security first. |
| Routing options | Listed per network pattern; the script does not select among them. | Add rules that pick one option from capability and posture. |
| Document production | Reference documents and the dataset are generated from the rule table. | Hand-write each design. |


---

[Home](../README.md) | [Reading plan](reading-plan.md) | Next: [Edge](02-edge.md)
