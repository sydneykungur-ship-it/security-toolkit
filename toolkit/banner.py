from toolkit.client import TCPClient


class BannerGrabber:
    def __init__(self, host, port, timeout=1):
        self.host = host
        self.port = port
        self.timeout = timeout

    def grab(self):
        try:
            with TCPClient(self.host, self.port, self.timeout) as client:
                    return client.receive().strip()
        except TimeoutError:
             return "No banner received (timeout)"
        except ConnectionRefusedError:
             return "Connection refused: port is closed"
        except OSError as e:
                return f"Error: {e}"

if __name__ == "__main__":
    grabber = BannerGrabber("127.0.0.1", 2222)
    print(grabber.grab())