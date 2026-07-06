"""Network utilities for authorized scanning and ARP interaction."""

from typing import Dict, List, Optional

try:
    import scapy.all as scapy
except ImportError:  # pragma: no cover
    scapy = None


def scan_network(network: str, timeout: float = 2.0) -> List[Dict[str, str]]:
    """Scan an IPv4 network range using ARP discovery."""
    if scapy is None:
        raise RuntimeError("scapy is required for network scanning")

    arp = scapy.ARP(pdst=network)
    ether = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether / arp
    answered, _ = scapy.srp(packet, timeout=timeout, verbose=False)
    results = []
    for _, received in answered:
        results.append({"ip": received.psrc, "mac": received.hwsrc})
    return results


def print_scan_results(results: List[Dict[str, str]]) -> None:
    """Print network scan results."""
    if not results:
        print("No hosts found.")
        return
    print("Discovered hosts:")
    for host in results:
        print(f"  - IP: {host['ip']}  MAC: {host['mac']}")


def arpspoof(target_ip: str, spoof_ip: str, target_mac: Optional[str] = None) -> None:
    """Send a single ARP reply packet for educational use on an authorized network."""
    if scapy is None:
        raise RuntimeError("scapy is required for ARP spoofing")

    packet = scapy.ARP(op=2, pdst=target_ip, psrc=spoof_ip)
    if target_mac:
        packet.hwdst = target_mac
    scapy.send(packet, verbose=False)
    print(f"Sent ARP reply to {target_ip} claiming {spoof_ip}")
