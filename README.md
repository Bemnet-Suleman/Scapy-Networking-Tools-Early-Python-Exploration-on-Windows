# NE Scripts

Educational network and password utilities for authorized penetration testing and security learning.

> Use these tools only on systems and networks where you have explicit permission. Unauthorized scanning, spoofing, or packet injection may violate the law.

## Project Structure

- `main.py` - CLI entry point for network scan, ARP spoofing demo, password brute-force demo, and stream server.
- `ne_tools/` - reusable Python modules for network and password utilities.
- `legacy/` - original script files preserved for reference.

## Installation

1. Install Python 3.10+.
2. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the CLI with one of the subcommands:

```bash
python main.py scan --network 192.168.1.0/24
python main.py arpspoof --target 192.168.1.100 --spoof 192.168.1.1
python main.py password --target abc --max-length 3 --verbose
python main.py server --host 0.0.0.0 --port 5050
```

## Modules

- `ne_tools/network_tools.py` - network scanning and ARP reply utilities.
- `ne_tools/password_demo.py` - educational brute-force password guessing.
- `ne_tools/stream_server.py` - simple threaded TCP server for interactive demos.

## Notes

- The `password` subcommand is a demonstration of brute-force search, not a production cracking tool.
- `arpspoof` is included for educational testing on authorized networks only.
- Preserve `legacy/` files if you want to compare the original work.
