# Port Scanner

A Python-based tool that scans a target for open ports within a user-defined range.

## What it does
- Takes a target domain or IP as input
- Accepts a custom port range from the user
- Uses threading for fast concurrent scanning
- Prints all open ports found

## Requirements
- Python 3.x
- `socket` and `threading` modules (both built into Python, no install needed)

## Usage
1. Run the script: `python port-scanner.py`
2. Enter the target domain or IP when prompted
3. Enter the start and end port numbers

## Legal Disclaimer
This tool is for educational purposes and authorized testing only. Only use against targets you own or have explicit permission to scan. Unauthorized use is illegal.
