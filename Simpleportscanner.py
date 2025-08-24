import socket
import sys

import pyfiglet
from platform import architecture
from time import gmtime, strftime
from termcolor import colored

pyfiglet_banner = pyfiglet.figlet_format("simple scanner by Ali")
print("-" * 50)
print(" local time " + strftime("%a, %d %b %Y %H:%M:%S", gmtime()))
print(pyfiglet_banner)
print("-" * 50)

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
socket.setdefaulttimeout(1)
host = (input("[X] Enter Ip address or hostname to scan: "))


def portscanner(port):
    if sock.connect_ex((host, port)):
        print(colored("port {} is  is closed".format(port), 'red'))
    else:
        print(colored("port {} is opened".format(port), 'green'))


for port in range(1, 4000):
    portscanner(port)
print("The architecture is " + (architecture()[0]))
print("-" * 50)
