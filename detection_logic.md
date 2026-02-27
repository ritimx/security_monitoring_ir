# Detection Logic Documentation
Security Monitoring & Incident Response System
Author: Ritim

---

## 1. Detection Methodology Overview

This system uses rule-based log analysis with event correlation to detect suspicious behavior. 
Detection is based on:

- Pattern Matching
- Threshold-based Analysis
- Privilege Validation
- Behavioral Correlation
- Risk Scoring

The detection engine processes raw logs and identifies anomalies based on predefined security rules.

---

## 2. Detection Rules & Logic

---

### Rule 1: Brute Force Attack Detection

**Trigger Condition:**
- 3 or more LOGIN_FAILED attempts from the same IP address.

**Logic Used:**
- Maintain counter for failed login attempts per IP.
- If failed attempts ≥ 3 → Flag as High Severity Incident.

**Security Reasoning:**
Multiple failed login attempts indicate password guessing or automated attack.

**Risk Level:** High

---

### Rule 2: Unauthorized Admin Access

**Trigger Condition:**
- ADMIN_ACCESS event where user ≠ "admin"

**Logic Used:**
- Check role validation.
- If non-admin user attempts admin access → Flag as Critical.

**Security Reasoning:**
Privilege escalation attempt or misconfigured access control.

**Risk Level:** Critical

---

### Rule 3: Suspicious File Deletion

**Trigger Condition:**
- FILE_DELETED event by non-admin user.

**Logic Used:**
- Validate role before allowing critical action.
- Non-admin deletion → High Severity.

**Security Reasoning:**
Possible insider threat or compromised account.

**Risk Level:** High

---

### Rule 4: Suspicious Foreign IP Detection

**Trigger Condition:**
- Login from IP ranges marked suspicious (e.g., 85.x.x.x, 203.x.x.x)

**Logic Used:**
- Check IP prefix.
- Flag as Medium Severity.

**Security Reasoning:**
Unusual geographic login may indicate account compromise.

**Risk Level:** Medium

---

### Rule 5: Multiple Account Access from Same IP

**Trigger Condition:**
- Same IP accessing more than 2 different user accounts.

**Logic Used:**
- Maintain IP → User mapping.
- If user count > 2 → Flag incident.

**Security Reasoning:**
Credential stuffing or shared attacker system.

**Risk Level:** Medium

---

## 3. Risk Scoring Model

| Severity  | Risk Score |
|-----------|------------|
| Low       | 1          |
| Medium    | 2          |
| High      | 3          |
| Critical  | 4          |

Risk score helps in prioritizing incident response.

---

## 4. Incident Lifecycle Flow

1. Log Ingestion
2. Pattern Matching
3. Event Correlation
4. Incident Classification
5. Risk Scoring
6. Alert Generation
7. Response Suggestion
8. Report Export (JSON)

---

## 5. False Positive Considerations

- Legitimate user may forget password
- Shared office network may show multiple users
- Admin misconfiguration may generate alerts

Mitigation:
- Add whitelist support
- Add user behavior baseline
- Integrate IP reputation API

---

## 6. Security Limitations

- Rule-based detection only
- No real-time log streaming
- No machine learning anomaly detection
- Static suspicious IP detection

Future versions can improve these limitations.