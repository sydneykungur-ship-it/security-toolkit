import socket

HOST = "127.0.0.1"
PORT = 2222
GREETING = b"SSH-2.0-TestServer\r\n"

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# 1. Bind the socket to (HOST, PORT)
server.bind((HOST, PORT))
# 2. Start listening, with room for 1 waiting connection
server.listen(1)

print(f"Demo  server listening on {HOST}:{PORT}")

while True:
    # 3. wait for client: conn, addr = ...
    conn, addr = server.accept()
    print(f"Connection from {addr}")
    # 4. send GREETING over connn
    conn.sendall(GREETING)
    # 5. close conn
    conn.close()
