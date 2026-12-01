import socket
import threading
import time

def handle_client(conn, addr):
    try:
        print(f"Connected: {addr}")
        time.sleep(5)
    finally:
        conn.close()
        print(f"Connection Closed: {addr}")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    server.bind(("127.0.0.1", 5000))
    server.listen()

    # Wait at most 1 second for a client
    server.settimeout(1.0)

    print("Server started on 127.0.0.1:5000")
    print("Waiting for client...", flush=True)

    while True:
        try:
            conn, addr = server.accept()
            thread = threading.Thread(
                target=handle_client,
                args=(conn, addr)
            )
            thread.start()

        except socket.timeout:
            continue

except KeyboardInterrupt:
    print("\nServer Shutting Down...")

finally:
    server.close()
    print("Server socket closed.")