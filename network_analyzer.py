from scapy.all import sniff, IP, TCP, UDP

def analyze_packet(packet):
    if IP in packet:
        print("Source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)

        if TCP in packet:
            print("Protocol: TCP")
        elif UDP in packet:
            print("Protocol: UDP")
        else:
            print("Protocol: Other")

        print("----------------------")

print("Network Traffic Analyzer Started")

sniff(prn=analyze_packet, count=10, store=False)
