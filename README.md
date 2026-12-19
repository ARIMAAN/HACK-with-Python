# HACK with Python

A personal journey into cybersecurity and automation with Python. Each folder is a small, self-contained project exploring an offensive-security tool or network utility — written to understand how the technique works, not to be used against systems you do not own.

> ### ⚠️ Legal & ethical use
> These scripts are for **education and authorised testing only**. Run them only on machines and networks you own or have explicit written permission to test (e.g. a local lab VM or a purposely vulnerable target). Never use them against third parties. The author accepts no liability for misuse.

---

## Projects

| # | Folder | What it explores |
| --- | --- | --- |
| 01 | [01-NetworkScanner](01-NetworkScanner/) | Scan a network for live hosts and open ports (ARP + TCP scanning with Scapy) |
| 02 | [02-mac_changer](02-mac_changer/) | Change a network interface's MAC address for privacy/testing |
| 03 | [03-arp_spoof](03-arp_spoof/) | ARP spoofing to intercept traffic between two hosts on a LAN |
| 04 | [04-packet_sniffer](04-packet_sniffer/) | Sniff and inspect packets (with Scapy) |
| 05 | [05-DNS](05-DNS/) | DNS spoofing in a controlled lab network |
| 06 | [06-Crawler](06-Crawler/) | Web crawling, form extraction and a small vulnerability scanner |
| 07 | [07-keylogger](07-keylogger/) | Keystroke logging concepts (educational; use only on your own machine) |
| 08 | [08-reverse_backdoor_packless](08-reverse_backdoor_packless/) | Reverse shell/backdoor concepts and a listener |
| 09 | [09-malware](09-malware/) | Malware concepts such as file download-and-execute and persistence demos |

Every folder has its own `README.md` with specifics and run instructions.

---

## Repository structure

```text
HACK-with-Python/
├── 01-NetworkScanner/
├── 02-mac_changer/
├── 03-arp_spoof/
├── 04-packet_sniffer/
├── 05-DNS/
├── 06-Crawler/
├── 07-keylogger/
├── 08-reverse_backdoor_packless/
├── 09-malware/
├── LICENSE
└── README.md
```

---

## Getting started

**Requirements:** Python 3, pip. Most network scripts need Scapy; a few need extra packages noted in each folder's README.

> **Recommended:** run inside a dedicated **virtual machine** (e.g. Kali/Ubuntu VM) with no access to personal or production networks. Some scripts need root/sudo and raw-socket support.

```bash
git clone https://github.com/ARIMAAN/HACK-with-Python.git
cd HACK-with-Python

# Choose a project
cd 01-NetworkScanner
cat README.md

# Install dependencies (example)
pip install scapy

# Run as described in that folder's README
python networkscanner.py --help
```

On Windows, packet-sniffing/spoofing scripts may require Npcap and administrator privileges; Linux/macOS usually need `sudo`. Always read the folder README before running a script.

---

## Notes on a few projects

- **01-NetworkScanner** includes both ARP ping and port-scanning variants; it accepts a target IP/range and reports live hosts/open ports.
- **06-Crawler** bundles wordlists (`passwords.txt`, `files-and-dirs-wordlist.txt`) for directory and login testing against your own lab targets.
- **08 / 09** include compiled Windows binaries (`.exe`) alongside the Python source. Treat them as untrusted samples: scan/analyse in an isolated VM and rebuild from source where possible.
- Scripts are intentionally small and educational; expect rough edges and hard-coded defaults.

---

## Contributing

This is primarily a personal learning repository. Feedback, issues and safer/cleaner implementations are welcome — open an issue or pull request.

---

## License

Released under the [MIT License](LICENSE).
