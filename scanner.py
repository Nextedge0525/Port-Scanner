import socket
import threading

common_services = {
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL"
}

def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.3)

        if sock.connect_ex((host, port)) == 0:
            service = common_services.get(port, "Unknown")
            print(f"Checking port {port}")
            print(f"[OPEN] {port} -> {service}")

        sock.close()
    except:
        pass


def scan_ports(host, start, end):
    print(f"Scanning {host}...\n")

    threads = []

    for port in range(start, end + 1):
        t = threading.Thread(target=scan_port, args=(host, port))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()


host = input("Target: ")
scan_ports(host, 1, 1000)