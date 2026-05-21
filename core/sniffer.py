from scapy.all import sniff, IP
from core.logger import log_packet
from core.detector import detect_anomaly

def process_packet(packet):

    try:
        if packet.haslayer(IP):

            src_ip = packet[IP].src
            dst_ip = packet[IP].dst
            protocol = packet[IP].proto

            data = {
                "src": str(src_ip),
                "dst": str(dst_ip),
                "protocol": str(protocol)
            }

            print(f"{src_ip} -> {dst_ip} | Protocol: {protocol}")

    
            log_packet(data)

        
            detect_anomaly(data)

    except Exception as e:
        print("Packet Error:", e)


def start_sniffing():

    print("🚀 Network Traffic Analyzer Started...")

    sniff(
        prn=process_packet,
        store=False
    )


start_sniffing()