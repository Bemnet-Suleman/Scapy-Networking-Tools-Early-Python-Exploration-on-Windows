# NE Scripts - Project Organization Summary

## Overview
This project contains educational network and password utilities designed for authorized penetration testing and security learning. The tools are intended for use only on systems and networks where you have explicit permission. Unauthorized scanning, spoofing, or packet injection may violate the law.
the original legacy code was designed in earl days of exploration and learning, and has been refactored into a more modular and maintainable structure.
- `password_cracker.py` → Educational **password brute-force demo** (refactored)
- `server (1).py` → Simple **TCP stream server** (refactored)
- `mim.py` → **Network tools** including ARP scanning/spoofing (refactored)

All original code is preserved in `legacy/` for reference.

---

## Project Structure

```
ne_scripts/
├── main.py                    # CLI entry point (handles all operations)
├── ne_tools/                  # Reusable package modules
│   ├── __init__.py
│   ├── network_tools.py       # ARP scanning & spoofing utilities
│   ├── password_demo.py       # Brute-force password demonstration
│   └── stream_server.py       # TCP stream server
├── legacy/                    # Original scripts (preserved)
│   ├── old_mim.py
│   ├── old_password_cracker.py
│   ├── old_server.py
│   ├── mim_original.py
│   ├── password_cracker_original.py
│   └── server_1_original.py
├── README.md                  # User-facing documentation
├── requirements.txt           # Python dependencies
├── pyproject.toml             # Package metadata (PEP 517)
├── LICENSE                    # MIT license
├── .gitignore                 # Git ignore rules
└── test_validate.py           # Quick module tests
```

---

## Key Improvements

### 1. **Modularity**
- Code is split into focused, reusable functions instead of loose scripts.
- Each module has a single responsibility.

### 2. **Documentation**
- Docstrings on all public functions.
- Type hints for clarity and IDE support.
- README with usage examples.

### 3. **CLI Interface**
- Single `main.py` entry point with subcommands for all tools:
  - `python main.py scan` - Network ARP scanning
  - `python main.py arpspoof` - ARP spoofing demo
  - `python main.py password` - Brute-force password demo
  - `python main.py server` - Start TCP stream server

### 4. **Standards Compliance**
- `pyproject.toml` for modern Python packaging (PEP 517).
- `.gitignore` excludes common artifacts.
- `LICENSE` (MIT) for open-source publication.

### 5. **Error Handling**
- Better error messages (e.g., scapy not installed).
- Graceful server shutdown with Ctrl+C.

---

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
# Installs: scapy
```

### 2. Run the CLI
```bash
# Network scanning (requires admin/root on many systems)
python main.py scan --network 192.168.1.0/24

# ARP spoofing demo (authorized network only)
python main.py arpspoof --target 192.168.1.100 --spoof 192.168.1.1

# Brute-force password demo
python main.py password --target abc --max-length 3 --verbose

# Start TCP stream server
python main.py server --host 0.0.0.0 --port 5050
```

---


## Module Reference

### `network_tools.py`
- `scan_network(network, timeout)` - Discover hosts via ARP
- `print_scan_results(results)` - Pretty-print scan output
- `arpspoof(target_ip, spoof_ip, target_mac)` - Send ARP reply

### `password_demo.py`
- `generate_candidates(charset, max_length)` - Generator for password candidates
- `brute_force_password(target, charset, max_length, verbose)` - Guess a password

### `stream_server.py`
- `StreamServer` - Simple threaded TCP server class
  - `start()` - Listen for connections
  - `handle_client(client, address)` - Process a single connection
  - `send_file(client, path)` - Send file over socket

---

## Important Notes

⚠️ **Legal & Ethical**
- Use these tools **only on networks and systems you own or have explicit permission to test**.
- Unauthorized network scanning, ARP spoofing, or password attacks are illegal in most jurisdictions.
- This project is for **educational purposes only**.

---

