"""Detect disposable email addresses by their MX servers.

pip install dnspython
python is_disposable.py someone@example.com
"""
import sys
import urllib.request

import dns.resolver

LIST_URL = "https://raw.githubusercontent.com/mailvetted/disposable-email-mx/main/data/disposable-email-mx.txt"


def load_hosts(url: str = LIST_URL) -> set[str]:
    with urllib.request.urlopen(url, timeout=10) as r:
        return {line.strip() for line in r.read().decode().splitlines() if line.strip()}


def mx_hosts(domain: str) -> list[str]:
    try:
        answers = dns.resolver.resolve(domain, "MX", lifetime=5)
    except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer, dns.resolver.NoNameservers, dns.exception.Timeout):
        return []
    return [a.exchange.to_text().rstrip(".").lower() for a in answers]


def is_disposable(email: str, hosts: set[str]) -> bool:
    domain = email.rsplit("@", 1)[-1].strip().lower()
    for mx in mx_hosts(domain):
        if any(mx == h or mx.endswith("." + h) for h in hosts):
            return True
    return False


if __name__ == "__main__":
    known = load_hosts()
    for address in sys.argv[1:]:
        print(address, "disposable" if is_disposable(address, known) else "not detected")
