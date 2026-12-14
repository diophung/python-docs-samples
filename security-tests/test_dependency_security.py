"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def pins(path, package):
    text = (ROOT / path).read_text(encoding="utf-8")
    pattern = rf"^\s*{re.escape(package)}\s*==\s*([^\s#;]+)"
    return re.findall(pattern, text, re.MULTILINE | re.IGNORECASE)


class DependencySecurity(unittest.TestCase):
    def test_pyjwt_iap_req_txt(self):
        values = pins("iap/requirements.txt", "pyjwt")
        self.assertTrue(values, "Missing pyjwt iap/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.10.1"))

    def test_cryptography_iap_req_txt(self):
        values = pins("iap/requirements.txt", "cryptography")
        self.assertTrue(values, "Missing cryptography iap/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("44.0.3"))

    def test_ipython_bigquery_cloud_client_req_txt(self):
        values = pins("bigquery/cloud-client/requirements.txt", "ipython")
        self.assertTrue(values, "Missing ipython bigquery/cloud-client/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("7.34.0"))

    def test_ipython_bigquery_storage_to_dataframe_req_txt(self):
        values = pins("bigquery_storage/to_dataframe/requirements.txt", "ipython")
        self.assertTrue(values, "Missing ipython bigquery_storage/to_dataframe/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("7.34.0"))

    def test_ipython_bigquery_datalab_migration_req_txt(self):
        values = pins("bigquery/datalab-migration/requirements.txt", "ipython")
        self.assertTrue(values, "Missing ipython bigquery/datalab-migration/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("7.34.0"))

    def test_pyyaml_testing_req_txt(self):
        values = pins("testing/requirements.txt", "pyyaml")
        self.assertTrue(values, "Missing pyyaml testing/req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("6.0.2"))


if __name__ == "__main__":
    unittest.main()
