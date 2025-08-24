from scapy.all import *

for pkt in sniff(iface='Ethernet'):
    print('\n' + 'packet:' + str(pkt.summary()))  # \n MEANS NEW LINE
