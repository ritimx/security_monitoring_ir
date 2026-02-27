# 🛡️ Security Monitoring & Incident Response System

Mini SOC (Security Operations Center) Simulation Project  
👨‍💻 Author: Ritim  
🛠️ Tech Stack: Python  

---

## 📌 Project Overview

This project simulates how a real-world Security Operations Center (SOC) monitors logs, detects suspicious activities, classifies incidents, and suggests response actions.

The system demonstrates practical Blue Team concepts including:

- Log Monitoring
- Suspicious Activity Detection
- Incident Classification
- Risk Scoring
- Automated Response Workflow
- Structured JSON Reporting

---

## 🏗️ System Architecture

![Architecture](assets/architecture.png)

### Workflow:

Log File → Detection Engine → Incident Classification →  
Risk Scoring → Response Engine → JSON Report Export

---

## 📂 Project Structure

![Project Structure](assets/project_structure.png)

```bash
security_monitoring_ir/
│
├── assets/
│   ├── architecture.png
│   ├── project_structure.png
│   ├── terminal_output.png
│   └── json_report.png
│
├── data/
│   └── logs.txt
│
├── core/
│   ├── log_reader.py
│   ├── detection_engine.py
│   ├── incident_classifier.py
│   └── response_engine.py
│
├── reports/
│   └── incident_report.json
│
├── monitor.py
└── README.md


---

## 🔍 Detection Capabilities

The system detects the following security incidents:

- ✅ Brute Force Attacks (3+ failed login attempts from same IP)
- ✅ Unauthorized Admin Access
- ✅ Suspicious File Deletion by non-admin users
- ✅ Suspicious / Foreign IP Login
- ✅ Multiple Account Access from Same IP
- ✅ Credential Stuffing Pattern

Each detected incident is classified as:

- Low
- Medium
- High
- Critical

A numerical risk score is assigned for prioritization.

---

▶️ How To Run
python monitor.py

After execution:

Alerts will be displayed in the terminal

A structured JSON report will be generated inside:

reports/incident_report.json
🖥️ Sample Output

Example:

🚨 INCIDENT ALERT 🚨
Type: Brute Force Attack
IP: 192.168.1.10
Severity: High
Risk Score: 3
Response: Block IP and reset credentials.