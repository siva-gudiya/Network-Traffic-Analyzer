from collections import defaultdict

ip_counter = defaultdict(int)
alert_threshold = 15

def detect_anomaly(data):
    src_ip = data.get("src")
    ip_counter[src_ip] += 1

    if ip_counter[src_ip] == alert_threshold:
        print(f"🚨 ALERT: Possible DDoS/Scanning from {src_ip}")

    elif ip_counter[src_ip] > alert_threshold:
        print(f"⚠ Continued suspicious activity: {src_ip}")