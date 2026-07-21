# Network Scanner

A Python script that scans a local network range, detects live hosts, and identifies open ports and running services. Results are exported to a clean CSV file for easy review.

## What it does

- Scans a given IP range (e.g. `192.168.1.0/24`)
- Detects which hosts are up
- Identifies open ports and the service/product running on each
- Saves everything to `scan_results.csv`

## Requirements

- Python 3.8+
- [Nmap](https://nmap.org/download.html) installed and on PATH
- `python-nmap` library

## Installation

```bash
pip install python-nmap
```

Make sure Nmap itself is installed separately (the Python library is just a wrapper around it).

## Usage

1. Open `scanner.py` and set your network range:
```python
ip_range = '192.168.1.0/24'
```
2. Run the script:
```bash
python scanner.py
```
3. Check `scan_results.csv` for the output.

## Example output

| ip | state | port | protocol | service | product |
|---|---|---|---|---|---|
| 192.168.1.1 | up | 23 | tcp | telnet | |
| 192.168.1.1 | up | 80 | tcp | http | |
| 192.168.1.47 | up | 445 | tcp | microsoft-ds | |

## A note on findings

Running this on my own network flagged port 23 (telnet) open on my router. Telnet is unencrypted and outdated — a good example of why routine scans like this are useful even on a home network, not just in professional settings.

## ⚠️ Authorized use only

This tool is for scanning networks you own or have explicit permission to test. Scanning networks without authorization is illegal in most jurisdictions. Use responsibly.
