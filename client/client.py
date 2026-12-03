import socket

HOST = "127.0.0.1"
PORT = 5001

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))
        print("Connected to server!")
        print("Commands: PING, ECHO <message>, QUIT")

        reader = client.makefile("r", encoding="utf-8")

        while True:
            message = input("\nEnter command: ")

            if not message:
                continue

            client.sendall((message + "\n").encode("utf-8"))

            response = reader.readline()

            if not response:
                print("Server disconnected.")
                break

            response = response.rstrip("\n")
            print(f"Server: {response}")

            if message.strip().upper() == "QUIT":
                break

    except ConnectionRefusedError:
        print("Could not connect to server.")

    finally:
        client.close()
        print("Client disconnected.")


if __name__ == "__main__":
    main()