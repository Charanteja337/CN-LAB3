import socket
import os

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5000))

print("1. Send Text")
print("2. Send File")

choice = input("Enter your choice: ")

if choice == "1":
    message = input("Enter message: ")
    client.sendall(b"TEXT")
    client.sendall(message.encode())

elif choice == "2":
    path = input("Enter file path: ")

    client.sendall(b"FILE")
    client.recv(1024)

    client.sendall(os.path.basename(path).encode())
    client.recv(1024)

    with open(path, "rb") as f:
        while True:
            data = f.read(4096)
            if not data:
                break
            client.sendall(data)

    print("File sent successfully")

client.close()