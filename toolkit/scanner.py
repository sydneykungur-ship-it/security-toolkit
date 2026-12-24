import socket


class PortScanner:
    """checks which TCP port are open on a host."""
    def __init__(self, hosts, ports, timeout=0.5):
        self.hosts = hosts
        self.ports = ports
        self.timeout = timeout
        self.open_ports = []

    def _is_open(self, port):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(self.timeout)
            result = s.connect_ex((self.hosts, port))
            return result == 0
        
    def run(self):
        for port in self.ports:
            if self._is_open(port):
                self.open_ports.append(port)
        return self.open_ports

    def report(self):
        if self.open_ports:
            return f"Open ports on {self.hosts}: {', '.join(map(str, self.open_ports))}"
        else:
            return f"No open ports found on {self.hosts}"

if __name__ == "__main__":
    scanner = PortScanner("127.0.0.1", [20, 80, 443])
    scanner.run()
    print(scanner.report())
