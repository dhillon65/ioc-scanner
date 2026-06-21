import re

IP_REGEX = r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"

DOMAIN_REGEX = (
    r"\b(?:[a-zA-Z0-9]"
    r"(?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+"
    r"[a-zA-Z]{2,}\b"
)


def extract_iocs(content: str) -> dict:
    """
    Extract IP addresses and domains from content.
    """

    ips = list(set(re.findall(IP_REGEX, content)))
    domains = list(set(re.findall(DOMAIN_REGEX, content)))

    return {
        "ips": ips,
        "domains": domains
    }