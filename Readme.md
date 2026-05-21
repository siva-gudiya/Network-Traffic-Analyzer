# Real-Time Network Traffic Analyzer (Cybersecurity Project)

<div align="center">
 A Professional Cybersecurity Monitoring System  
Built using Python, Flask, Scapy & Pandas  

</div>

# Project Overview

The **Real-Time Network Traffic Analyzer** is a cybersecurity-based monitoring system that captures live network packets, analyzes traffic behavior, detects anomalies, and visualizes data through a professional web dashboard.

This project simulates a **mini SOC (Security Operations Center) tool** used for monitoring network activity and identifying suspicious behavior in real time.

# Key Features

-  Real-time packet sniffing using Scapy
- Live network traffic monitoring
- Source & Destination IP tracking
- TCP / UDP protocol identification
- Basic anomaly detection system
- CSV-based traffic logging
- Flask-powered web dashboard
-  Cybersecurity-themed UI (hacker style interface)

# System Architecture

Packet Sniffer (Scapy)
        ↓
Traffic Logger (CSV Storage)
        ↓
Analyzer (Data Processing)
        ↓
Flask Web Dashboard
        ↓
User Visualization

#  Tech Stack

- Python 
- Flask 
- Scapy 
- Pandas 
- HTML, CSS 

📁 Project Structure

```
Network-Traffic-Analyzer/
│
├── app.py                     # Flask backend server
├── requirements.txt           # Dependencies
├── README.md                  # Project documentation
│
├── core/
│   ├── sniffer.py            # Packet capture engine
│   ├── analyzer.py           # Traffic analysis
│   ├── detector.py           # Threat detection logic
│   ├── logger.py             # CSV logging system
│
├── data/
│   └── traffic_logs.csv      # Captured packet data
│
├── templates/
│   └── dashboard.html        # Web UI dashboard
│
└── static/
    └── style.css             # Styling file
```

 🚀 How to Run the Project

1️⃣ Install Dependencies
```bash
pip install -r requirements.txt

2️⃣ Start Packet Sniffer
```bash
python -m core.sniffer

3️⃣ Start Flask Dashboard
```bash
python app.py

4️⃣ Open in Browser

http://127.0.0.1:5000

📊 Dashboard Features

- Live packet monitoring table
- Total packet count
- Protocol visualization (TCP/UDP)
- Real-time network updates
- Cybersecurity themed UI

🚨 Security Features (Basic)

- Detects unusual traffic patterns
- Tracks repeated source IP activity
- Monitors network behavior anomalies

🔮 Future Enhancements

- 🤖 Machine Learning-based anomaly detection
- 📡 Real-time alert system (email/notification)
- 🌍 IP geolocation tracking
- 📊 Graph-based traffic visualization
- 🧠 Advanced IDS/IPS system

🎯 Use Cases

- Cybersecurity final-year project
- SOC analyst training simulation
- Network traffic analysis learning
- Intrusion detection system demo
- Ethical hacking learning tool


🏆 Outcome

This project demonstrates strong skills in:
- Network Security
- Packet Analysis
- Real-time data processing
- Flask web development
- Cybersecurity system design
