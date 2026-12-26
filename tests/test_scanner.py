import socket
import unittest

from toolkit.scanner import PortScanner


class TestPortScanner(unittest.TestCase):
    def setUp(self):
        self.server = socket.socket()
        self.server.bind(("127.0.0.1", 0))
        self.server.listen(1)
        self.port = self.server.getsockname()[1]

    def tearDown(self):
        self.server.close()

    def test_finds_open_port(self):
        scanner = PortScanner("127.0.0.1", [self.port])
        self.assertEqual(scanner.run(), [self.port])

    def test_ignores_closed_port(self):
        self.server.close() 
        scanner = PortScanner("127.0.0.1", [self.port])
        self.assertEqual(scanner.run(), [])

if __name__ == "__main__":
    unittest.main()