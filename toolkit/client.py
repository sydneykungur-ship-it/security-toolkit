import socket


class TCPClient:
    """Reuseable version of a basic socket client."""
    def __init__(self, host, port, timeout=5):
        self.host = host 
        self.port = port
        self.timeout = timeout
        self.sock = None

    def connect(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.settimeout(self.timeout)
        self.sock.connect((self.host, self.port))

    def send(self, text):
        self.sock.sendall(text.encode())

    def recevie(self, size=4096):
        return self.sock.recv(size).decode(errors="replace")

    def close(self):
        if self.sock:
            self.sock.close()
            self.sock = None

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, *exc):
        self.close()

    # Usage:
# with TCPClient("www.google.com", 80) as c:
#
# c.send("GET / HTTP/1.1\r\nHost: www.google.com\r\nConnection: close\r\n\r\n")
#
# print(c.receive()[:200])

if __name__ == "__main__":
    with TCPClient("www.google.com", 80) as c:
        c.send("GET / HTTP/1.1\r\nHost: www.google.com\r\nConnection: close\r\n\r\n")
        print(c.recevie()[:200])

        
