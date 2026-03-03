def detect_anomaly(traffic_value):
    threshold = 100

    if traffic_value > threshold:
        print("[Detection Agent] 🚨 Anomaly Detected")
        return True
    else:
        print("[Detection Agent] Normal Traffic")
        return False