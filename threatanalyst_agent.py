def classify_threat(traffic_value):

    if traffic_value >= 200:
        threat_type = "DDoS Attack"
        risk_score = 1.0
    elif traffic_value >= 150:
        threat_type = "Brute Force Attack"
        risk_score = 0.85
    else:
        threat_type = "Suspicious Activity"
        risk_score = 0.6

    print(f"[Classification Agent] Threat Identified: {threat_type}")
    print(f"[Classification Agent] Risk Score: {risk_score}")

    return threat_type, risk_score