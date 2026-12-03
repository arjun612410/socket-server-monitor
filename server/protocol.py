def extract_messages(buffer, data):
    buffer += data
    messages = []

    while b"\n" in buffer:
        message, buffer = buffer.split(b"\n", 1)
        messages.append(message)

    return messages, buffer

def process_command(message):
    message = message.decode("utf-8").rstrip("\r")

    parts = message.split(" ", 1)

    command = parts[0].upper()
    argument = parts[1] if len(parts) > 1 else ""

    if command == "PING":
        return "PONG", False
    elif command == "ECHO":
        return argument, False
    elif command == "QUIT":
        return "Goodbye!", True
    else:
        return f"Unknown command: {command}", False

