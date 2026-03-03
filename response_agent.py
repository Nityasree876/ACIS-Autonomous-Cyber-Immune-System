ip_reputation = {}

def adaptive_block(ip_address, threat_type, risk_score):

    print("\n[Defense Strategist Agent] ⚠ Risk Score:", risk_score)

    # Update reputation
    if ip_address not in ip_reputation:
        ip_reputation[ip_address] = 1
    else:
        ip_reputation[ip_address] += 1

    repeat_count = ip_reputation[ip_address]

    # Escalation logic
    if repeat_count >= 2:
        action = "Permanent Block"
        print(f"[Defense Strategist Agent] 🛑 Permanent Block Executed on {ip_address}")
    else:
        action = "Temporary Block"
        print(f"[Defense Strategist Agent] 🛑 Temporary Block Executed on {ip_address}")

    print(f"[Defense Strategist Agent] 🔁 Repeat Count: {repeat_count}")

    # Forensic Ledger
    print("[Forensic Ledger Agent] Recording security event...")

    with open("logs.txt", "a") as file:
        file.write(
            f"IP: {ip_address} | Threat: {threat_type} | "
            f"Risk: {risk_score} | Action: {action} | "
            f"Repeat Count: {repeat_count}\n"
        )

    print("[Defense Strategist Agent] ✔ Threat Neutralized\n")