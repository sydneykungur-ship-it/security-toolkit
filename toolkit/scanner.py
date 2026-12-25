import socket
from concurrent.futures import ThreadPoolExecutor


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
        with ThreadPoolExecutor(max_workers=100) as pool:
            results = pool.map(self._is_open, self.ports)
        self.open_ports = [p for p, is_open in zip(self.ports, results) if is_open]
        return self.open_ports

    def report(self):
        if self.open_ports:
            return f"Open ports on {self.hosts}: {', '.join(map(str, self.open_ports))}"
        else:
            return f"No open ports found on {self.hosts}"

if __name__ == "__main__":
    scanner = PortScanner("104.21.14.184", [20, 80, 443])
    scanner.run()
    print(scanner.report())
