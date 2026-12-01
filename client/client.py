import socket
import time

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5000))

print("Connected to server!")

time.sleep(7)

client.close()
print("Client disconnected.")