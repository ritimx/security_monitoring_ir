def classify_incident(incident):
    severity_score = {
        "Low": 1,
        "Medium": 2,
        "High": 3,
        "Critical": 4
    }

    incident["risk_score"] = severity_score.get(incident["severity"], 1)
    return incident