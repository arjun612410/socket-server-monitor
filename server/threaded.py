import socket
import threading
import logging
from pathlib import Path

from server.protocol import extract_messages, process_command

HOST = "127.0.0.1"
PORT = 5000

LOG_FILE = Path(__file__).resolve().parent.parent / "logs" / "server.log"

LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger(__name__)

def handle_client(conn, addr):
    print(f"Connected: {addr}")
    logger.info("Client connected: %s", addr)

    buffer = b""

    try:
        while True:
            data = conn.recv(1024)

            if not data:
                break

            messages, buffer = extract_messages(buffer, data)

            for message in messages:
                response, should_close = process_command(message)

                conn.sendall(
                    (response + "\n").encode("utf-8")
                )

                print(f"Client {addr}: {message.decode('utf-8')}")
                logger.info(
                    "Client %s sent command: %s",
                    addr,
                    message.decode("utf-8")
                )

                if should_close:
                    return

    except ConnectionError as e:
        print(f"Connection error with {addr}: {e}")
        logger.warning("Connection error with %s: %s", addr, e)

    finally:
        conn.close()
        print(f"Connection Closed: {addr}")
        logger.info("Client disconnected: %s", addr)

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    try:
        server.bind((HOST, PORT))
        server.listen()
        server.settimeout(1.0)

        print(f"Threaded server started on {HOST}:{PORT}")
        print("Waiting for Clients...")
        logger.info("Threaded server started on %s:%s", HOST, PORT)

        while True:
            try:
                conn, addr = server.accept()

                thread = threading.Thread(
                    target = handle_client,
                    args = (conn, addr)
                )

                thread.start()
            except socket.timeout:
                continue

    except KeyboardInterrupt:
        print("\nServer shutting down...")

    finally:
        server.close()
        print("Server socket closed")

if __name__ == "__main__":
    main()