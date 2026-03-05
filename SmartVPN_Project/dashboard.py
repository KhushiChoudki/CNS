import json
import os

LOG_FILE = os.path.join("data", "activity.json")

def show_dashboard():
    """
    Reads activity.json and displays a summary of data sent.
    """
    if not os.path.exists(LOG_FILE):
        print("❌ No activity data found. Please run simulator.py first.")
        return

    with open(LOG_FILE, "r") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            print("❌ Log file is empty or corrupted.")
            return

    total_kb = 0
    for entry in data:
        # data_size is stored as "500kb", so we strip "kb" and convert to int
        size_str = entry.get("data_size", "0kb").replace("kb", "")
        total_kb += int(size_str)

    # Convert KB to MB
    total_mb = total_kb / 1024

    print("=" * 30)
    print("📊 SMART VPN DASHBOARD")
    print("=" * 30)
    print(f"Total Packets Sent: {len(data)}")
    print(f"Total Data Sent today: {total_mb:.2f} MB")
    print("=" * 30)

if __name__ == "__main__":
    show_dashboard()
