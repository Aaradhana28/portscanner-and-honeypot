import socket

def scan_ports(target, ports):
    print(f"\nScanning target: {target}\n")
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((target, port))
        if result == 0:
            print(f"[OPEN] Port {port}")
        else:
            print(f"[CLOSED] Port {port}")
        s.close()

if __name__ == "__main__":
    target_ip = input("Enter target IP: ")
    common_ports = [21, 22, 23, 25, 80, 443]
    scan_ports(target_ip, common_ports)