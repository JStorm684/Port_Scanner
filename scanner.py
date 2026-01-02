import socket
import threading
from datetime import datetime

target = input("Enter target IP or domain: ")

print("-" * 50)
print(f"Scanning target: {target}")
print(f"Scan started at: {datetime.now()}")
print("-" * 50)

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((target, port))

        if result == 0:
            try:
                banner = s.recv(1024).decode().strip()
                if banner:
                    print(f"[+] Port {port} OPEN | Service: {banner}")
                else:
                    print(f"[+] Port {port} OPEN | Service: Unknown")
            except:
                print(f"[+] Port {port} OPEN | Service: Unknown")

        s.close()

    except:
        pass


threads = []

for port in range(1, 1025):
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("-" * 50)
print(f"Scan finished at: {datetime.now()}")

