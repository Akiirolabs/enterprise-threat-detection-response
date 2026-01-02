# MITRE ATT&CK Mapping

This lab uses a single intrusion chain dataset with events mapped to ATT&CK-style phases.

## Techniques (Example Mapping)
- Initial Access: Phishing / user execution
- Execution: Suspicious PowerShell / script interpreter usage
- Credential Access: LSASS access attempt / credential dump indicators
- Lateral Movement: Remote service / SMB / admin share pattern
- Persistence: Run key / scheduled task creation pattern
- Command and Control: Periodic outbound "beacon" behavior
- Exfiltration: Unusual outbound transfer volume pattern

## Why This Matters
Mapping detections to ATT&CK demonstrates:
- Detection coverage planning
- Gaps and compensating controls
- Mature SOC reporting (coverage + metrics)

