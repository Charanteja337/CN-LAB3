import socket
import os

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("0.0.0.0", 5000))
server.listen(1)

print("Server is waiting for client...")

client, address = server.accept()
print("Connected to:", address)

data = client.recv(1024).decode()

if data == "TEXT":
    message = client.recv(4096).decode()
    print("Message received:", message)

elif data == "FILE":
    client.sendall(b"READY")
    filename = client.recv(1024).decode()
    filename = os.path.basename(filename)
    client.sendall(b"OK")

    with open("received_" + filename, "wb") as f:
        while True:
            data = client.recv(4096)
            if not data:
                break
            f.write(data)

    print("File received successfully")

client.close()
server.close()