import socket
import time

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5001))

print("Connected to async server!")

time.sleep(7)

client.sendall(b"Hello Server!")

response = client.recv(1024)
print("Server response:", response.decode())

client.close()