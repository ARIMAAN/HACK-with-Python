# DNS Spoofing Tool

This Python script is designed to perform DNS spoofing by intercepting DNS queries and providing a fake IP address for specific domains. It uses `netfilterqueue` to capture packets and `scapy` to manipulate them.

## Prerequisites

*   Python 3
*   `netfilterqueue` library:
    ```bash
    pip install netfilterqueue
    ```
*   `scapy` library:
    ```bash
    pip install scapy
    ```

## Setup (IPTables Rules)

Before running the script, you need to configure `iptables` to redirect DNS traffic to the `netfilterqueue`.

**For local machine testing (intercepting your own traffic):**

```bash
sudo iptables -I INPUT -j NFQUEUE --queue-num 0
sudo iptables -I OUTPUT -j NFQUEUE --queue-num 0
```

**For forwarding traffic (e.g., on a router or gateway to spoof other devices):**

```bash
sudo iptables -I FORWARD -j NFQUEUE --queue-num 0
```

**Important:** Remember to flush `iptables` rules after you are done to restore normal network behavior:

```bash
sudo iptables --flush
```

## Usage

Run the script as root:

```bash
sudo python3 dns_spoof.py
```

## How it Works

The script intercepts DNS response packets (`DNSRR`). If the queried domain (e.g., "www.bing.com" in the current example) matches, it modifies the DNS answer to point to a specified IP address (e.g., '142.250.193.142', which is a Google IP). It then recalculates checksums and payload length before re-injecting the modified packet back into the network stream.
