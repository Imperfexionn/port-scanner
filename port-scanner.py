import socket
import threading

user_webtarget=input("Enter a target URL to scan:\n")
user_Startport=int(input("Enter a port number to begin scanning from:\n"))
user_Endport=int(input("Enter a port number to complete scanning till:\n"))

def scan_ports(port):
    s = socket.socket()
    s.settimeout(0.5)
    result = s.connect_ex((user_webtarget, port))
    if result == 0:
        print(f"Port {port} is Open.")
    s.close()
  
for port in range(user_Startport, user_Endport+1, 1):
    task = threading.Thread(target=scan_ports, args=(port,))
    task.start()
