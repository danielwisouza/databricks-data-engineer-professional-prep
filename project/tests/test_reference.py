"""Teste local e independente do ambiente Databricks, para validar as fixtures e invariantes."""
import json
import unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[2]/"datasets"
class TestSyntheticOrders(unittest.TestCase):
    def test_expected_cdc_result(self):
        events=[json.loads(line) for name in ("orders_batch1.jsonl","orders_batch2.jsonl") for line in (DATA/name).read_text().splitlines() if line.strip()]
        good=[e for e in events if e["order_id"] and e["seq"] is not None and e["op"] in ("I","U","D") and e["amount"] is not None and e["amount"]>=0]
        latest={}
        for e in good:
            k=e["order_id"]
            if k not in latest or e["seq"]>latest[k]["seq"]:
                latest[k]=e
        current={k:v for k,v in latest.items() if v["op"]!="D"}
        self.assertEqual(set(current),{"O001","O004"})
        self.assertEqual(sum(e["amount"] for e in current.values()),150.0)
        self.assertEqual([e["order_id"] for e in events if e not in good],["O003"])
if __name__=="__main__":
    unittest.main()
