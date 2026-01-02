# IR Playbook — Suspected C2 Beacon

## Trigger
Alert fires on `event.action:c2_beacon` with periodic behavior and known-bad/unknown external destination.

## Immediate Triage (10 minutes)
- Identify host: `host.name`
- Identify process: `process.name`
- Identify destination: `dst.ip`
- Check for prior events on the host:
  - persistence signals
  - credential access attempts
  - lateral movement indicators

## Investigation Pivots (Kibana)
- `host.name:"<HOST>" AND @timestamp:[now-24h TO now]`
- `dst.ip:"<IP>" AND @timestamp:[now-7d TO now]`
- `process.name:"<PROC>"`

## Containment
- Isolate host (EDR action in real life)
- Block destination IP/domain at firewall/proxy
- Disable or reset associated accounts if credential access occurred

## Eradication & Recovery
- Remove persistence mechanism (scheduled task / run key)
- Validate no additional hosts beacon to the same destination
- Reimage if necessary based on scope

## Evidence to Preserve
- Event timeline export
- Process command line & parent process (if available)
- Destination intelligence notes
- Affected user accounts

## Reporting
- Impact summary, scope, dwell time estimate
- Lessons learned and detection tuning notes

