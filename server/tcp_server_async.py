import asyncio

async def handle_client(reader, writer):
    addr = writer.get_extra_info("peername")

    print(f"Connected: {addr}")

    try:
        while True:
            data = await reader.read(1024)

            if not data:
                break

            message = data.decode("utf-8")
            print(f"Client {addr}: {message}")

            writer.write(data)
            await writer.drain()
    except ConnectionError as e:
        print(f"Connection error with {addr}: {e}")
    finally:
        writer.close()
        await writer.wait_closed()
        print(f"Connection Closed: {addr}")

async def main():
    server = await asyncio.start_server(
        handle_client,
        "127.0.0.1",
        5001
    )

    print("Async server started on 127.0.0.1:5001")

    async with server:
        await server.serve_forever()

asyncio.run(main())