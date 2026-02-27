from collections import defaultdict
import re

def detect_threats(logs):
    failed_logins = defaultdict(int)
    ip_user_map = defaultdict(set)
    incidents = []

    for log in logs:
        ip_match = re.search(r'ip=(\S+)', log)
        user_match = re.search(r'user=(\S+)', log)

        if not ip_match or not user_match:
            continue

        ip = ip_match.group(1)
        user = user_match.group(1)

        ip_user_map[ip].add(user)

        # Brute Force Detection
        if "LOGIN_FAILED" in log:
            failed_logins[ip] += 1
            if failed_logins[ip] >= 3:
                incidents.append({
                    "type": "Brute Force Attack",
                    "ip": ip,
                    "user": user,
                    "severity": "High"
                })

        # Unauthorized Admin Access
        if "ADMIN_ACCESS" in log and user != "admin":
            incidents.append({
                "type": "Unauthorized Admin Access",
                "ip": ip,
                "user": user,
                "severity": "Critical"
            })

        # File Deletion by Non Admin
        if "FILE_DELETED" in log and user != "admin":
            incidents.append({
                "type": "Suspicious File Deletion",
                "ip": ip,
                "user": user,
                "severity": "High"
            })

        # Foreign IP Detection
        if ip.startswith("85.") or ip.startswith("203."):
            incidents.append({
                "type": "Suspicious Foreign IP Login",
                "ip": ip,
                "user": user,
                "severity": "Medium"
            })

    # Multiple Accounts from Same IP
    for ip, users in ip_user_map.items():
        if len(users) > 2:
            incidents.append({
                "type": "Multiple Account Access",
                "ip": ip,
                "user": list(users),
                "severity": "Medium"
            })

    return incidents