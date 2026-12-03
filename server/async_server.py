import asyncio
import logging
from pathlib import Path

from server.protocol import extract_messages, process_command

HOST = "127.0.0.1"
PORT = 5001

LOG_FILE = Path(__file__).resolve().parent.parent / "logs" / "server.log"

LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger(__name__)

async def handle_client(reader, writer):
    addr = writer.get_extra_info("peername")
    print(f"Connected: {addr}")
    logger.info("Client connected: %s", addr)

    buffer = b""

    try:
        while True:
            data = await reader.read(1024)

            if not data:
                break

            messages, buffer = extract_messages(buffer, data)

            for message in messages:
                response, should_close = process_command(message)

                writer.write(
                    (response + "\n").encode("utf-8")
                )

                await writer.drain()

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
        writer.close()
        await writer.wait_closed()
        print(f"Connection Closed: {addr}")
        logger.info("Client disconnected: %s", addr)

async def main():
    server = await asyncio.start_server(
        handle_client,
        HOST,
        PORT
    )

    print(f"Async server started on {HOST}:{PORT}")
    print("Waiting for clients...")
    logger.info("Async server started on %s:%s", HOST, PORT)

    async with server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())