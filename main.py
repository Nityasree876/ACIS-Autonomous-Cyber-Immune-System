import random
from sentinel_agent import detect_anomaly
from threatanalyst_agent import classify_threat
from response_agent import adaptive_block, ip_reputation

print("===================================================")
print(" ACIS – Autonomous Cyber Immune System")
print("===================================================\n")

print("[Head Agent] System Monitoring Started...\n")

# Simulated traffic (repeat DDoS to show escalation)
traffic_data = [51, 107, 210, 115, 144, 205, 173, 210]

for traffic_value in traffic_data:

    print(f"[Head Agent] Incoming Traffic Value: {traffic_value}")

    anomaly_detected = detect_anomaly(traffic_value)

    if anomaly_detected:

        threat_type, risk_score = classify_threat(traffic_value)

        print("[Head Agent] Triggering Adaptive Response Agent...\n")

        # 🔥 Force repeat IP for DDoS to demonstrate escalation
        if traffic_value >= 200:
            ip_address = "192.168.1.99"   # Same attacker
        else:
            ip_address = f"192.168.1.{random.randint(1,255)}"

        adaptive_block(ip_address, threat_type, risk_score)

print("===================================================")
print("[Head Agent] Monitoring Completed.")
print("===================================================\n")

print("[Head Agent] Session Analytics:")
print(f"Total Unique Malicious IPs: {len(ip_reputation)}")
print("System Status: Stable and Adaptive")