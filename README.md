# NETWORK TRAFFIC SNIFFER

A lightweight, Python-based network packet analyzer featuring a high-contrast, stylized Command Line Interface (CLI). This tool intercepts real-time network traffic, dissects IP headers, and identifies Transport Layer protocols (TCP/UDP).

**Author:** Rayane/Erwxn

---

## Overview

This utility provides a terminal-based dashboard to monitor network packets. It utilizes the `rich` library to render a high-contrast, readable table layout, distinguishing protocols via color coding while maintaining accessibility on dark terminal backgrounds.

### Key Features

- **Real-time Packet Interception:** Captures live traffic from the active network interface.
- **Protocol Identification:** Automatically detects and classifies TCP and UDP packets.
- **High-Contrast UI:** Optimized color scheme (Yellow/Magenta/Green) for immediate visual parsing.
- **Detailed Output:** Displays Source IP, Destination IP, Ports, and raw summary data.
- **Permissions Check:** Includes built-in error handling for privilege requirements.

---

## Prerequisites

Ensure Python 3.x is installed on your system.

### Dependencies

- **scapy**: For packet manipulation and sniffing.
- **rich**: For the terminal user interface.

To install the required libraries, execute:

```bash
pip install scapy rich
````

### System Requirements

  - **Linux/macOS:** Requires `libpcap` (usually pre-installed) and root privileges.
  - **Windows:** Requires [Npcap](https://npcap.com/) (ensure "Install Npcap in WinPcap API-compatible Mode" is selected during installation).

-----

## Usage

Network sniffing requires raw socket access, which necessitates administrative privileges.

### Linux / macOS

Run the script using `sudo`:

```bash
sudo python3 sniffer.py
```

### Windows

Launch Command Prompt or PowerShell as **Administrator**, then run:

```bash
python sniffer.py
```

-----

## Configuration

The script is configured to capture a set number of packets by default. To modify this behavior, edit the `count` parameter in the `__main__` block at the bottom of the script:

```python
if __name__ == "__main__":
    # Change 'count' to 0 for infinite capture (use Ctrl+C to stop)
    start_sniffer(count=50)
```

-----

## Legal Disclaimer

**FOR EDUCATIONAL PURPOSES ONLY.**

This software is developed for network administration, diagnostics, and security research. The developer assumes no liability and is not responsible for any misuse or damage caused by this program. Ensure you have authorization before analyzing traffic on any network you do not own or administer.

-----

© Rayane/Erwxn. All Rights Reserved.

```
```
