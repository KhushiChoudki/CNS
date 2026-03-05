import time
import random
from logger import log_packet

def simulate_traffic(num_packets: int = 20):
    """
    Simulates sending packets and logs them.
    """
    protocols = ["AES", "ChaCha20"]
    print(f"🚀 Starting Traffic Simulator: Sending {num_packets} packets...")
    
    for i in range(1, num_packets + 1):
        # Generate random size between 100kb and 1000kb
        data_size = random.randint(100, 1000)
        protocol = random.choice(protocols)
        
        log_packet(data_size, protocol)
        print(f"[{i}/{num_packets}] Sent {data_size}kb via {protocol}")
        
        # Small delay to simulate real-time traffic
        time.sleep(0.1)

    print("\n✅ Simulation complete. Check data/activity.json for logs.")

if __name__ == "__main__":
    simulate_traffic(20)
