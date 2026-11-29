import socket

def check_port(target, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex((target, port))
    sock.close()
    if result == 0:
        return f"Port {port} on {target} is OPEN"
    return f"Port {port} on {target} is CLOSED"

host = input("Enter domain or IP (e.g., scanme.nmap.org): ")
port_num = int(input("Enter port number (e.g., 80): "))
print(check_port(host, port_num))
