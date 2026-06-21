import unittest

from scanner.extractor import extract_iocs


class TestIOCScanner(unittest.TestCase):

    def test_ip_extraction(self):

        sample = "Connection from 185.220.101.42"

        result = extract_iocs(sample)

        self.assertIn(
            "185.220.101.42",
            result["ips"]
        )

    def test_domain_extraction(self):

        sample = "Visit evil-domain.com"

        result = extract_iocs(sample)

        self.assertIn(
            "evil-domain.com",
            result["domains"]
        )


if __name__ == "__main__":
    unittest.main()