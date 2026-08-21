# Subdomain Finder

A small wordlist-based subdomain checker written in Python.

> **For authorized testing only.** Only scan domains you own or have explicit permission to test.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

The included wordlist contains a few starter entries. Add one subdomain label per line to `subdomains.txt` for your own authorized tests.

```bash
python subdomain_finder.py -d example.com -w subdomains.txt

# Optional timeout in seconds
python subdomain_finder.py -d example.com -w subdomains.txt --timeout 5
```

The script reports hosts that return an HTTP status below 400. Timeouts, connection failures, and TLS errors are skipped.

## Files

- `subdomain_finder.py` — scanner CLI
- `subdomains.txt` — starter wordlist
- `requirements.txt` — Python dependencies

## Disclaimer

This project is for learning and authorized security testing. You are responsible for complying with applicable laws, terms of service, and written authorization requirements.
