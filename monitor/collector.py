import psutil
from datetime import datetime
import time
import signal
import subprocess
import logging 

running = True

def signal_handler(signum, frame):
    global running 
    running = False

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

def top_processes():
    process_list = []
    
    for proc in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
        try:
            info = proc.info

            if info["memory_percent"] is not None:
                process_list.append(info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    sorted_list = sorted(process_list, key=lambda p: p["memory_percent"], reverse=True)

    return sorted_list[:5]

def run_command():
    try:
        result = subprocess.run(
            ["tasklist"],
            capture_output=True,
            text=True,
            timeout=5
        )
    except (subprocess.TimeoutExpired, subprocess.SubprocessError):
        return None

    return result.stdout

if __name__ == "__main__":
    logging.basicConfig(
        filename="../logs/monitor.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s"
    )

    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    logging.info("Monitor started")

    while running:
        result = collect()
        print(
            f"{result['timestamp']} "
            f"CPU {result['cpu_usage']:.1f}% "
            f"MEM {result['memory_usage']:.1f}% "
            f"DISK {result['disk_usage']:.1f}%"
        )

        processes = top_processes()

        logging.info("Top 5 processes by memory usage:")

        for proc in processes:
            logging.info(
                f"PID: {proc['pid']} | "
                f"Name: {proc['name']} | "
                f"Memory: {proc['memory_percent']:.2f}%"
            )

        command_output = run_command()

        if command_output:
            logging.info("System command executed successfully")
            logging.info(command_output[:500])
        else:
            logging.error("System command execution failed")
                
        time.sleep(2)

    print("System Monitor Stopped.")

    logging.info("Monitor stopped cleanly")