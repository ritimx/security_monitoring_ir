def respond(incident):
    print("\n🚨 INCIDENT ALERT 🚨")
    print("Type:", incident["type"])
    print("IP:", incident["ip"])
    print("User:", incident["user"])
    print("Severity:", incident["severity"])
    print("Risk Score:", incident["risk_score"])

    if incident["severity"] == "Critical":
        print("Response: Disable account, Block IP, Start forensic investigation.")
    elif incident["severity"] == "High":
        print("Response: Block IP, Reset credentials, Review access logs.")
    elif incident["severity"] == "Medium":
        print("Response: Monitor activity, Enable MFA.")
    else:
        print("Response: Log and observe.")