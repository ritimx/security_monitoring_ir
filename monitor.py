from core.log_reader import read_logs
from core.detection_engine import detect_threats
from core.incident_classifier import classify_incident
from core.response_engine import respond
import json

def main():
    logs = read_logs("data/logs.txt")
    incidents = detect_threats(logs)

    classified_incidents = []

    if incidents:
        for incident in incidents:
            classified = classify_incident(incident)
            classified_incidents.append(classified)
            respond(classified)

        # Save report
        with open("reports/incident_report.json", "w") as f:
            json.dump(classified_incidents, f, indent=4)

    else:
        print("✅ No incidents detected.")

if __name__ == "__main__":
    main()