#!/usr/bin/env python3
"""Wordlist-based subdomain finder for authorized security testing."""

import argparse
from pathlib import Path

import requests
from colorama import Fore, init

init(autoreset=True)


def find_subdomains(domain: str, wordlist: str, timeout: float = 3.0) -> list[str]:
    domain = domain.strip().rstrip(".")
    found = []
    print(f"{Fore.CYAN}[*] Scanning: {domain}{Fore.RESET}")

    with Path(wordlist).open("r", encoding="utf-8") as file:
        for line in file:
            word = line.strip()
            if not word or word.startswith("#"):
                continue

            subdomain = f"{word}.{domain}"
            url = f"https://{subdomain}"
            try:
                response = requests.get(
                    url,
                    timeout=timeout,
                    allow_redirects=True,
                    headers={"User-Agent": "subdomain-finder/1.0"},
                )
                if response.status_code < 400:
                    found.append(url)
                    print(f"{Fore.GREEN}[+] Found: {url} ({response.status_code}){Fore.RESET}")
            except requests.RequestException:
                # Unreachable hosts, TLS errors, and timeouts are skipped.
                continue

    print(f"{Fore.CYAN}[*] Found {len(found)} subdomain(s).{Fore.RESET}")
    return found


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Find responding subdomains from a wordlist. Authorized testing only."
    )
    parser.add_argument("-d", "--domain", required=True, help="Target domain you own or are authorized to test")
    parser.add_argument("-w", "--wordlist", required=True, help="Path to a newline-separated wordlist")
    parser.add_argument("-t", "--timeout", type=float, default=3.0, help="Request timeout in seconds (default: 3)")
    args = parser.parse_args()

    find_subdomains(args.domain, args.wordlist, args.timeout)
