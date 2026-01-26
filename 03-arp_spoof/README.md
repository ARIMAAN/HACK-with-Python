# ARP Spoofing Tool

This Python script is an ARP (Address Resolution Protocol) spoofing tool designed for educational purposes and network security testing. It allows an attacker to intercept traffic between two devices on a local network by sending forged ARP messages.

## What is ARP Spoofing?

ARP spoofing (also known as ARP poisoning) is a type of attack in which an attacker sends falsified ARP messages over a local area network. This results in the attacker's MAC address being linked to the IP address of a legitimate computer or server on the network. Once the attacker's MAC address is connected to an authentic IP address, the attacker will begin to receive any data that is intended for that IP address.

## How It Works

The script continuously sends forged ARP responses to both the target machine and the gateway (router). It tells the target machine that the attacker's MAC address is the gateway's MAC address, and it tells the gateway that the attacker's MAC address is the target's MAC address. This effectively positions the attacker's machine in the middle of all communication between the target and the gateway, allowing for packet interception.

## Prerequisites

*   **Python 3**: Ensure you have Python 3 installed.
*   **Scapy**: Install Scapy using `pip install scapy`.
*   **Linux-based OS**: This script is typically run on Linux systems.
*   **Root Privileges**: The script requires root privileges to send raw packets.
*   **IP Forwarding**: To ensure that traffic continues to flow between the target and the gateway (preventing a denial of service), IP forwarding must be enabled on the attacker's machine. You can enable it temporarily with:
    ```bash
    echo 1 > /proc/sys/net/ipv4/ip_forward
    ```
    Remember to disable it after you're done or after the system restarts for security.

## Usage

To run the script, you need to provide the target IP address and the gateway IP address.

```bash
sudo python3 arpsoof.py -t <TARGET_IP_ADDRESS> -g <GATEWAY_IP_ADDRESS>
```

### Arguments:

*   `-t` or `--target`: Specifies the IP address of the target machine.
*   `-g` or `--gateway`: Specifies the IP address of the gateway (router).

### Example:

To spoof ARP for a target at `192.168.1.100` and a gateway at `192.168.1.1`:

```bash
sudo python3 arpsoof.py -t 192.168.1.100 -g 192.168.1.1
```

The script will continuously send spoofed ARP packets. To stop the attack and restore ARP tables, press `CTRL + C`.
