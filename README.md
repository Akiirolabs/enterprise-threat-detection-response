# Enterprise Threat Detection & Response Program (Blue Team SOC Simulation)

This project simulates a realistic SOC workflow: telemetry ingestion, ATT&CK-aligned detections, investigation pivots, and executive-ready reporting.

## What This Demonstrates
- Detection engineering (Sigma + translated KQL)
- Correlation across identity, endpoint, and network-style logs
- SOC triage and investigation workflow (timeline + pivots)
- Incident response playbooks & reporting deliverables (analyst + executive)

## Architecture (Local Lab)
- Elasticsearch (stores events)
- Kibana (search, dashboards, investigations)
- Python replay tool (injects a realistic intrusion chain dataset)
- Sigma detections + KQL queries (detection-as-code)

## Quick Start
### 1) Start the SOC stack
```bash
make up
make health
```

### 2) Replay the intrusion chain dataset into Elasticsearch

```bash
make replay
```

### 3) Investigate in Kibana

Open Kibana: [http://localhost:5601](http://localhost:5601)
Search in Discover:

* Index: `soc-events`
* Useful fields: `event.action`, `user.name`, `host.name`, `src.ip`, `process.name`, `file.path`

### 4) Run detections (KQL)

See: `detections/kql/` and run queries inside Kibana Discover.

## Intrusion Chain (ATT&CK-style)

1. Phishing -> initial execution
2. Credential access
3. Lateral movement
4. Persistence
5. C2 beacon
6. Data staging + exfil attempt

## Deliverables

* Detections: `detections/sigma/` + `detections/kql/`
* Playbooks: `playbooks/`
* Reports: `reports/templates/`
* Dataset + Replayer: `data/sample_logs/` + `scripts/`

## Interview Demo Script (2–3 minutes)

1. `make up` + `make replay`
2. Show Kibana Discover: filter `event.action: "c2_beacon"`
3. Pivot to affected host/user, expand timeline
4. Show KQL detection query & explain severity + tuning
5. Open the Executive Summary template and walk through business impact

Prepared by Brian Bovell

