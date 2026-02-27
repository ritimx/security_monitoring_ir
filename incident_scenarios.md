# Incident Scenarios & Response Playbook
Security Monitoring & Incident Response System
Author: Ritim

---

## Scenario 1: Brute Force Attack

### Detection
- 3+ failed login attempts from same IP.

### Threat Impact
- Account compromise
- Data breach risk
- Unauthorized system access

### Incident Severity
High

### Response Steps
1. Block offending IP.
2. Lock affected account.
3. Force password reset.
4. Enable MFA (Multi-Factor Authentication).
5. Monitor for repeated attempts.

### Containment Strategy
- Firewall IP block.
- Temporary login restrictions.

### Recovery
- Reset credentials.
- Audit login logs.
- Notify affected user.

---

## Scenario 2: Unauthorized Admin Access

### Detection
- ADMIN_ACCESS event by non-admin user.

### Threat Impact
- Privilege escalation
- System configuration tampering
- Data manipulation

### Incident Severity
Critical

### Response Steps
1. Immediately disable account.
2. Block IP.
3. Review system changes.
4. Check for lateral movement.
5. Perform forensic log analysis.

### Containment Strategy
- Revoke elevated privileges.
- Reset access control lists.

### Recovery
- Restore modified configurations.
- Audit user permissions.
- Conduct security review.

---

## Scenario 3: Suspicious File Deletion

### Detection
- FILE_DELETED event by unauthorized user.

### Threat Impact
- Data destruction
- Operational disruption
- Ransomware possibility

### Incident Severity
High

### Response Steps
1. Disable user account.
2. Check deleted files.
3. Restore from backup.
4. Investigate account compromise.

### Containment Strategy
- Isolate affected system.
- Verify system integrity.

### Recovery
- Restore files.
- Reset credentials.
- Implement stricter file permissions.

---

## Scenario 4: Suspicious Foreign IP Login

### Detection
- Login from unusual IP range.

### Threat Impact
- Account takeover
- Geographic anomaly

### Incident Severity
Medium

### Response Steps
1. Verify user login activity.
2. Send security alert to user.
3. Recommend password reset.

### Containment Strategy
- Enable Geo-blocking.
- Activate MFA.

### Recovery
- Reset session tokens.
- Audit login history.

---

## Scenario 5: Multiple Account Access from Same IP

### Detection
- Single IP accessing more than 2 accounts.

### Threat Impact
- Credential stuffing
- Bot activity

### Incident Severity
Medium

### Response Steps
1. Block IP temporarily.
2. Check affected accounts.
3. Enable CAPTCHA.

### Containment Strategy
- Rate limiting.
- Monitor traffic patterns.

### Recovery
- Password reset for affected accounts.
- Strengthen authentication policy.

---

## Overall Incident Handling Workflow

1. Detection
2. Classification
3. Containment
4. Eradication
5. Recovery
6. Post-Incident Review

---

## Conclusion

This project simulates real-world SOC operations by implementing:

- Log monitoring
- Threat detection
- Risk classification
- Response workflow
- Incident documentation

It demonstrates practical understanding of Blue Team methodologies and incident response lifecycle.