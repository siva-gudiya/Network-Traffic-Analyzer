import csv
import os
from datetime import datetime

file_path = "data/traffic_logs.csv"

def log_packet(data):

    file_exists = os.path.isfile(file_path)

    with open(file_path, mode="a", newline="", encoding="utf-8") as file:

        fieldnames = ["src", "dst", "protocol", "timestamp"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists or os.stat(file_path).st_size == 0:
            writer.writeheader()

        writer.writerow({
            "src": data["src"],
            "dst": data["dst"],
            "protocol": data["protocol"],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })