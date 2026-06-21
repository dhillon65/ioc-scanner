# IOC Scanner

A Python-based Indicator of Compromise (IOC) Scanner for detecting suspicious IP addresses and domains in log files.

## Features

- Extract IPv4 addresses
- Extract domains
- Detect malicious indicators
- Generate JSON reports
- Risk scoring
- Command-line interface

## Installation

```bash
git clone https://github.com/dhillon65/ioc-scanner.git

cd ioc-scanner

pip install -r requirements.txt
```

## Usage

```bash
python main.py --file sample.log
```

## Run Tests

```bash
pytest
```

## Project Structure

```text
ioc-scanner/
├── data/
├── reports/
├── scanner/
├── tests/
├── main.py
└── README.md
```

## Example

Input:

```text
User connected to 185.220.101.42
DNS lookup to evil-domain.com
```

Output:

```json
{
    "malicious_ips": [
        "185.220.101.42"
    ],
    "malicious_domains": [
        "evil-domain.com"
    ],
    "risk_level": "MEDIUM"
}
```

## Skills Demonstrated

- Threat Hunting
- Incident Response
- IOC Analysis
- Python Automation
- Cybersecurity Tool Development