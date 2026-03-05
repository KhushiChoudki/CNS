import json
import os
from datetime import datetime

LOG_FILE = os.path.join("data", "activity.json")

def log_packet(data_size: int, protocol: str):
    """
    Logs packet information to activity.json.
    """
    # Ensure the data directory exists
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    
    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "data_size": f"{data_size}kb",
        "protocol": protocol
    }
    
    # Read existing data or start a new list
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []
    else:
        data = []
    
    data.append(entry)
    
    # Save back to file
    with open(LOG_FILE, "w") as f:
        json.dump(data, f, indent=4)

if __name__ == "__main__":
    # Test the logger
    log_packet(500, "AES")
    print(f"Logged a test packet to {LOG_FILE}")
