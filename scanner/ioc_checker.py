from pathlib import Path


def load_indicators(filepath: str) -> set:
    """
    Load indicators from a text file.
    """

    file_path = Path(filepath)

    if not file_path.exists():
        return set()

    with open(file_path, "r", encoding="utf-8") as file:
        return {
            line.strip().lower()
            for line in file
            if line.strip()
        }


def check_iocs(
    extracted: dict,
    malicious_ips: set,
    malicious_domains: set
) -> dict:
    """
    Compare extracted indicators with known malicious indicators.
    """

    found_ips = [
        ip
        for ip in extracted["ips"]
        if ip in malicious_ips
    ]

    found_domains = [
        domain
        for domain in extracted["domains"]
        if domain.lower() in malicious_domains
    ]

    return {
        "malicious_ips": found_ips,
        "malicious_domains": found_domains
    }