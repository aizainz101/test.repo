import socket

target = "scanme.nmap.org"
ports = [21, 22, 80, 443]

for port in ports:
    s = socket.socket()
    s.settimeout(1)
    try:
        s.connect((target, port))
        print(f"[+] Port {port} is OPEN")
    except:
        print(f"[-] Port {port} is closed")
    s.close()
