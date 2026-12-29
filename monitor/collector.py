import psutil
from datetime import datetime
import time
import signal

running = True

def signal_handler(signum, frame):
    global running 
    running = False

signal.signal(signal.SIGINT, signal_handler)

def get_cpu_usage():
    cpu = psutil.cpu_percent(interval=1)
    return cpu

def get_memory_usage():
    memory = psutil.virtual_memory().percent
    return memory

def get_disk_usage():
    disk = psutil.disk_usage("C:\\").percent
    return disk

def collect():
    cpu = get_cpu_usage()
    memory = get_memory_usage()
    disk = get_disk_usage()
    timestamp = datetime.now().strftime("%H:%M:%S")

    system_data = {
        "cpu_usage": cpu,
        "memory_usage": memory,
        "disk_usage": disk,
        "timestamp": timestamp
    }

    return system_data


if __name__ == "__main__":
    while running:
        result = collect()
        print(
            f"{result['timestamp']} "
            f"CPU {result['cpu_usage']:.1f}% "
            f"MEM {result['memory_usage']:.1f}% "
            f"DISK {result['disk_usage']:.1f}%"
        )
        time.sleep(2)

    print("System Monitor Stopped.")