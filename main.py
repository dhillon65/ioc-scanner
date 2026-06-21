import argparse
from pathlib import Path

from scanner.extractor import extract_iocs
from scanner.ioc_checker import (
    load_indicators,
    check_iocs
)
from scanner.report_generator import generate_report


def scan_file(file_path: str):

    path = Path(file_path)

    if not path.exists():
        print(f"[ERROR] File not found: {file_path}")
        return

    with open(path, "r", encoding="utf-8", errors="ignore") as file:
        content = file.read()

    extracted = extract_iocs(content)

    malicious_ips = load_indicators(
        "data/malicious_ips.txt"
    )

    malicious_domains = load_indicators(
        "data/malicious_domains.txt"
    )

    results = check_iocs(
        extracted,
        malicious_ips,
        malicious_domains
    )

    generate_report(
        filename=path.name,
        results=results,
        output_file="reports/scan_report.json"
    )


def main():

    parser = argparse.ArgumentParser(
        description="IOC Scanner"
    )

    parser.add_argument(
        "--file",
        required=True,
        help="File to scan"
    )

    args = parser.parse_args()

    scan_file(args.file)


if __name__ == "__main__":
    main()