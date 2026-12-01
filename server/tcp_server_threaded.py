import socket
import threading

def handle_client(conn, addr):
    try:
        print(f"Connected: {addr}")

        while True:
            data = conn.recv(1024)

            if not data:
                break

            message = data.decode("utf-8")
            print(f"Client {addr}: {message}")

            conn.sendall(data)

    except ConnectionError as e:
        print(f"Connection error with {addr}: {e}")

    finally:
        conn.close()
        print(f"Connection Closed: {addr}")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    server.bind(("127.0.0.1", 5000))
    server.listen()

    server.settimeout(1.0)

    print("Server started on 127.0.0.1:5000")
    print("Waiting for clients...")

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