import pandas as pd

def analyze_traffic():
    try:
        df = pd.read_csv("data/traffic_logs.csv")

        print("\n📊 TRAFFIC ANALYSIS REPORT")
        print("----------------------------")

        print("\nTop Source IPs:")
        print(df["src"].value_counts().head())

        print("\nTop Destination IPs:")
        print(df["dst"].value_counts().head())

        print("\nTotal Packets:", len(df))

    except Exception as e:
        print("No data yet or file missing:", e)