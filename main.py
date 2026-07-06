"""Command line entry point for the NE Scripts toolbox."""

import argparse
import sys

from ne_tools.network_tools import arpspoof, print_scan_results, scan_network
from ne_tools.password_demo import brute_force_password
from ne_tools.stream_server import StreamServer


def main() -> int:
    parser = argparse.ArgumentParser(
        description="NE Scripts: educational network and password utilities for authorized testing."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    scan_parser = subparsers.add_parser("scan", help="Scan a local network using ARP discovery")
    scan_parser.add_argument("--network", "-n", default="192.168.1.0/24", help="CIDR network to scan")

    spoof_parser = subparsers.add_parser("arpspoof", help="Send an ARP reply packet to a target")
    spoof_parser.add_argument("--target", required=True, help="Target IP address")
    spoof_parser.add_argument("--spoof", required=True, help="IP address to claim")
    spoof_parser.add_argument("--mac", help="Optional target MAC address")

    password_parser = subparsers.add_parser(
        "password", help="Demonstrate a brute-force password guess" 
    )
    password_parser.add_argument("--target", required=True, help="Target password to guess")
    password_parser.add_argument("--max-length", type=int, default=4, help="Maximum guessed password length")
    password_parser.add_argument(
        "--charset",
        default="abcdefghijklmnopqrstuvwxyz0123456789",
        help="Character set to use for guesses",
    )
    password_parser.add_argument("--verbose", action="store_true", help="Show progress during guessing")

    server_parser = subparsers.add_parser("server", help="Start a simple TCP stream server")
    server_parser.add_argument("--host", default="0.0.0.0", help="Server host to bind")
    server_parser.add_argument("--port", type=int, default=5050, help="Server port to bind")

    args = parser.parse_args()

    if args.command == "scan":
        results = scan_network(args.network)
        print_scan_results(results)
        return 0

    if args.command == "arpspoof":
        arpspoof(args.target, args.spoof, args.mac)
        return 0

    if args.command == "password":
        result = brute_force_password(
            target=args.target,
            charset=args.charset,
            max_length=args.max_length,
            verbose=args.verbose,
        )
        print("Password found!")
        print(f"  target: {result['target']}")
        print(f"  attempts: {result['attempts']}")
        print(f"  elapsed_seconds: {result['elapsed_seconds']:.2f}")
        return 0

    if args.command == "server":
        server = StreamServer(host=args.host, port=args.port)
        server.start()
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
