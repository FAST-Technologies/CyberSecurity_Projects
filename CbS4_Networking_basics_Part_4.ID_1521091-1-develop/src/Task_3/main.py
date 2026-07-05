from scapy.all import IP, TCP, Raw, send
message = "Dear Steel Cat! This is no attack, it's my humster Pinkie you should track"
ip_packet = IP(src="127.0.0.1", dst="127.0.0.1")
tcp_packet = TCP(sport=20, dport=12345, flags="S", seq=0)
raw_data = Raw(load=message)
packet = ip_packet / tcp_packet / raw_data
send(packet, verbose=False)