import json
from pathlib import Path


def calculate_risk(results: dict) -> str:

    total_hits = (
        len(results["malicious_ips"])
        + len(results["malicious_domains"])
    )

    if total_hits == 0:
        return "LOW"

    if total_hits <= 2:
        return "MEDIUM"

    return "HIGH"


def generate_report(
    filename: str,
    results: dict,
    output_file: str
) -> None:

    report = {
        "file": filename,
        "malicious_ips": results["malicious_ips"],
        "malicious_domains": results["malicious_domains"],
        "risk_level": calculate_risk(results)
    }

    Path(output_file).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\n========== IOC REPORT ==========")
    print(f"File: {filename}")

    print("\nMalicious IPs:")
    if report["malicious_ips"]:
        for ip in report["malicious_ips"]:
            print(f" - {ip}")
    else:
        print(" None")

    print("\nMalicious Domains:")
    if report["malicious_domains"]:
        for domain in report["malicious_domains"]:
            print(f" - {domain}")
    else:
        print(" None")

    print(f"\nRisk Level: {report['risk_level']}")
    print("================================\n")