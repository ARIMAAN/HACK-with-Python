# Packet Sniffer Tool

This Python script is a basic packet sniffer designed to capture and analyze HTTP traffic on a specified network interface. Its primary function is to identify HTTP requests and extract potential login credentials (usernames and passwords) from the raw payload of these requests.

## What is a Packet Sniffer?

A packet sniffer is a tool that captures data packets flowing across a computer network. This script specifically looks for HTTP (unencrypted web traffic) to demonstrate how sensitive information, like login credentials, can be exposed on unencrypted networks.

## How It Works

The script uses the `scapy` library to:
1.  **Sniff Packets**: Capture all packets traveling through a designated network interface.
2.  **Filter HTTP Requests**: Identify packets that are part of an HTTP GET or POST request.
3.  **Extract URLs**: Display the URL for each HTTP request.
4.  **Identify Login Info**: Look for common keywords (like 'username', 'password', 'login') within the raw data payload of HTTP POST requests, which often contain form submission data. If found, it prints the relevant payload.

## Prerequisites

*   **Python 3**: Ensure you have Python 3 installed.
*   **Scapy**: Install Scapy using `pip install scapy`.
*   **Linux-based OS**: This script is typically run on Linux systems.
*   **Root Privileges**: The script requires root privileges to sniff network traffic.
*   **IP Forwarding**: (Optional, but recommended for MITM scenarios) If you're using this sniffer as part of a Man-in-the-Middle (MITM) attack (e.g., after ARP spoofing), you'll need to enable IP forwarding on your machine so traffic continues to flow through you.
    ```bash
    echo 1 > /proc/sys/net/ipv4/ip_forward
    ```

## Usage

To run the script, you need to provide the network interface you want to sniff.

```bash
sudo python3 packetsniffer.py -i <INTERFACE_NAME>
```

### Arguments:

*   `-i` or `--interface`: Specifies the network interface to sniff (e.g., `eth0`, `wlan0`, `enp0s3`).

### Example:

To sniff traffic on the `enp0s3` interface:

```bash
sudo python3 packetsniffer.py -i enp0s3
```

The script will continuously display HTTP requests and any potential login information it detects. To stop the sniffer, press `CTRL + C`.
