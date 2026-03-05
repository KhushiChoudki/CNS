# SmartVPN Project

🚀 **SmartVPN** is a Python-based traffic simulator designed to model VPN network activity with integrated encryption and metric monitoring.

## 🌟 Features

- **Traffic Simulation**: Generates random network packets with varying sizes (100kb - 1000kb).
- **Encryption Support**: Simulates AES and ChaCha20 encryption protocols.
- **Activity Logging**: Automatically logs simulation data to `data/activity.json`.
- **Dashboard**: Simple CLI dashboard to track total packets sent and data throughput.
- **Crypto Testing**: Dedicated script to verify AES-GCM encryption and decryption.

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd SmartVPN_Project
   ```

2. **Set up a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/scripts/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install cryptography
   ```

## 🚀 Usage

### 1. Run the Traffic Simulator
Simulate 20 packets of network traffic:
```bash
python simulator.py
```

### 2. View the Dashboard
Check the summary of data sent:
```bash
python dashboard.py
```

### 3. Verify Encryption
Run the crypto test script:
```bash
python test_crypto.py
```

## 📂 Project Structure

- `simulator.py`: Logic for generating and sending simulated network packets.
- `logger.py`: Handles logging packet details to a JSON file.
- `dashboard.py`: Displays summarized network metrics.
- `test_crypto.py`: Verifies the encryption/decryption process.
- `data/`: Directory containing `activity.json` logs.

## 🛡️ License

MIT License.
