# ISA-95 levels and how they relate to this framework

![ISA-95 levels](../diagrams/isa-95.png)

Source drawing: [isa-95.drawio](../diagrams/isa-95.drawio).

## What ISA-95 is

ISA-95 is an ANSI/ISA standard series for integrating enterprise systems with control systems. IEC 62264 is the
international counterpart. ISA lists eight parts. Part 1 (models and terminology) was updated as
ANSI/ISA-95.00.01-2025. IEC edition numbers and years do not always match the ISA ones, so cite the one you used.

Its content on the interface between manufacturing control and the rest of the enterprise is based on the Purdue
Reference Model for computer integrated manufacturing. That is why the two names are often used together.

The main focus is level 3 (manufacturing operations) and information exchange within it and with level 4. It says
little about how to build levels 0 to 2.

## The levels

Levels are defined by **activity**, not by product or network.

| Level | Activity | Typical systems | Typical time frame |
|---|---|---|---|
| 4 | Business planning and logistics | ERP | months, weeks, days |
| 3 | Manufacturing operations management | MES, historian | days down to seconds |
| 2 | Monitoring and controlling the process | SCADA, HMI | real time, down to sub-second |
| 1 | Sensing and manipulating the process | sensors, actuators, PLC, RTU | |
| 0 | The physical process | machines | |

The product column is a convention, and sources disagree. ISA's own overview page puts PLCs at level 2 and SCADA
at level 3, while common Purdue-style drawings put PLCs at level 1 and SCADA at level 2. One product can also
span levels. Time frames are typical values, not requirements.

## How data moves through the levels

1. Level 0: the machine does something physical.
2. Level 1: sensors measure it and controllers act on it.
3. Level 2: operators and supervisory systems watch and adjust.
4. Level 3: data is collected over time, work is scheduled and performance is tracked.
5. Level 4: the business plans using summaries from level 3.

Detail and speed are highest at the bottom. Context and time horizon grow going up.

## Levels, zones and the DMZ

A level diagram by itself enforces nothing. Security comes from controls applied between groups of equipment.

- **Zones and conduits (IEC 62443):** a zone groups assets that share security requirements, and a conduit is the
  controlled communication between zones. ISA-62443-3-2 covers partitioning a system into them, assessing risk and
  setting a target security level for each. Zones follow risk, so they need not match levels one to one.
- **NIST SP 800-82 Rev. 3:** names the Purdue model, ISA-95 levels, a three-tier IIoT architecture, or a mix, as
  options for segmenting operational technology. It describes a DMZ between operations and the enterprise, and
  firewall rules that connect only adjacent levels or zones. A Rev. 4 draft was published in 2026.
- **"Level 3.5":** a common name for that industrial DMZ. It is a security convention, not an ISA-95 level.

## How this framework uses the levels

| Framework part | Placement |
|---|---|
| Acquisition | At the cell boundary, read only |
| Thin, reducing and local advisory edge | Level 3, or in the cell where an on-site deadline needs it |
| Supervisory edge | Same zone as its PLC, sending only bounded non-safety requests |
| Site network pattern | Carries digitalization traffic; existing control networks are left alone |
| Uplink | Leaves through the DMZ, outbound |
| Cloud | Outside the plant levels |

These placements are this framework's own choices, not requirements of ISA-95. See the
[decision framework](01-decision-framework.md) and the
[worked example](08-worked-example.md).

## Related standards and ideas

| Name | Relation to ISA-95 |
|---|---|
| ISA-88 / IEC 61512 | Batch control. Its equipment hierarchy overlaps ISA-95's; ISA-TR88.95.01 covers using both |
| OPC UA / IEC 62541 | Client-server and publish-subscribe on one information model. OPC 10030 maps ISA-95 models into it |
| MQTT | Lightweight publish-subscribe transport. It does not define topic structure or payload meaning |
| Sparkplug (ISO/IEC 20237) | Adds topic structure, payload definitions and state messages on top of MQTT |
| RAMI 4.0 (IEC PAS 63088) | A three-axis model whose hierarchy axis extends the IEC 62264 levels. The PAS is now withdrawn |
| NAMUR Open Architecture (NE 175) | Adds a separate monitoring and optimization path beside core control |
| Unified namespace | An industry practice, not a standard: systems publish to a shared structure instead of passing data level by level |

## Sources

Most ISA, IEC and ISO standard texts are paid. Statements above rest on free previews, official overview pages
and secondary summaries, not on the full standards. Check the edition and clause before relying on them.

- ISA, [ISA-95 standard overview](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard)
- ISA, [2025 update announcement](https://www.isa.org/news-press-releases/2025/april/update-to-isa-95-standard-addresses-integration-of)
- [IEC 62264-1:2013 free preview](https://cdn.standards.iteh.ai/samples/16715/d49a9bbae3d54b639880eeb8ef21b8e8/IEC-62264-1-2013.pdf) (level definitions, scope, Purdue basis)
- OPC Foundation, [ISA-95 common object model, time frames](https://reference.opcfoundation.org/ISA-95/v100/docs/4.2.3) and [OPC 10030](https://reference.opcfoundation.org/specs/OPC-10030/4.2)
- NIST, [SP 800-82 Rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf) and [Rev. 4 draft](https://csrc.nist.gov/pubs/sp/800/82/r4/ipd)
- ISA, [ISA-62443-3-2 preview](https://www.isa.org/getmedia/661c718f-8e64-446d-acf9-2c6286db1b33/isa-62443-3-2-preview.pdf)
- Palo Alto Networks, [What is the Purdue model](https://www.paloaltonetworks.com/cyberpedia/what-is-the-purdue-model-for-ics-security) (product placement, level 3.5)
- OPC Foundation, [OPC UA PubSub](https://reference.opcfoundation.org/specs/OPC-10000-14/4)
- OASIS, [MQTT 5.0](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html)
- [ISO/IEC 20237:2023 preview](https://assets.vde-verlag.de/iec-normen/preview-pdf/info_isoiec20237%7Bed1.0%7Den.pdf) (Sparkplug)
- IEC, [PAS 63088 record](https://webstore.iec.ch/en/publication/30082)
- Beckhoff, [NAMUR Open Architecture](https://www.beckhoff.com/en-us/industries/process-industry/namur-open-architecture-noa/)
- FlowFuse, [from the automation pyramid to a unified namespace](https://flowfuse.com/blog/2023/08/isa-95-automation-pyramid-to-unified-namespace) (vendor blog)

---

[Home](../README.md) | [Reading plan](reading-plan.md) | Previous: [All combinations](06-all-combinations.md) | Next: [Worked example](08-worked-example.md)
