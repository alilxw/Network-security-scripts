import pyfiglet
import sys
import socket
from platform import architecture
from datetime import datetime

ascii_banner = pyfiglet.figlet_format("PORT SCANNER by ALILOW")
print(ascii_banner)
if len(sys.argv) == 2:
    target = socket.gethostbyname(sys.argv[1])
else:
    print("Invalid amount of arguments , you must enter the ip")

print("-" * 50)
print("scanning target: " + target)
print("scanning started at : " + str(datetime.now()))
print("-" * 50)

try:
    for port in range(1, 999):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)

        result = s.connect_ex((target, port))
        if result == 0:
            print(" Port {} is open".format(port))
        s.close()
except KeyboardInterrupt:
    print("\n exiting program")
    sys.exit()
except socket.gaierror:
    print("\n Hostname cannot be resolved ")
    sys.exit()
except socket.error:
    print("the server is not responding")
    sys.exit()
print("The architecture is " + (architecture()[0]))
