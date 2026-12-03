import socket
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import Barrier

HOST = "127.0.0.1"
CLIENTS = 50

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 5000

barrier = Barrier(CLIENTS)

def test_client(client_id):
    try:
        barrier.wait(timeout=15)

        with socket.create_connection((HOST, PORT), timeout=10) as client:

            with client.makefile("r", encoding="utf-8") as reader:

                # Send PING
                client.sendall(b"PING\n")

                response = reader.readline().strip()

                if response != "PONG":
                    return False, f"Client {client_id}: Invalid PING response"

                
                # Send QUIT
                client.sendall(b"QUIT\n")

                response = reader.readline()

                print(f"Client {client_id} received QUIT response: {response!r}")

                if response.strip() != "Goodbye!":
                    return False, (
                        f"Client {client_id}: "
                        f"Expected Goodbye!, received {response!r}"
                    )

        return True, None

    except Exception as e:
        return False, f"Client {client_id}: {e}"

def main():

    print(f"Starting load test on port {PORT}")
    print(f"Total clients: {CLIENTS}")

    start_time = time.perf_counter()

    successful = 0
    failed = 0
    errors = []

    with ThreadPoolExecutor(max_workers=CLIENTS) as executor:

        futures = [
            executor.submit(test_client, i)
            for i in range(CLIENTS)
        ]

        for future in as_completed(futures):

            success, error = future.result()

            if success:
                successful += 1
            else:
                failed += 1
                errors.append(error)

    end_time = time.perf_counter()

    total_time = end_time - start_time

    print("\n========== LOAD TEST RESULTS ==========")
    print(f"Total clients: {CLIENTS}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"Total time: {total_time:.4f} seconds")

    if total_time > 0:
        print(f"Throughput: {successful / total_time:.2f} clients/sec")

    if errors:
        print("\nErrors:")
        for error in errors:
            print(error)

    print("=======================================")

if __name__ == "__main__":
    main()