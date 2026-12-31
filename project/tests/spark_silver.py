"""Run the actual Silver notebook against Spark without Databricks or Delta."""
import json
import runpy
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from pyspark.sql import DataFrame, SparkSession

ROOT = Path(__file__).resolve().parents[2]
NOTEBOOK = ROOT / "project/notebooks/02_silver.py"
PREFIX = "lab.retail.professional_lab_"
SCHEMA = ("order_id string, customer_id string, event_ts string, seq long, "
          "op string, amount double, status string")


class SilverCDC(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.spark = (SparkSession.builder.master("local[2]")
                     .appName("silver-cdc-tests")
                     .config("spark.ui.enabled", "false")
                     .config("spark.sql.shuffle.partitions", "2")
                     .getOrCreate())
        cls.addClassCleanup(cls.spark.stop)
        cls.spark.sparkContext.setLogLevel("ERROR")
        cls.events = [
            json.loads(line)
            for batch in (1, 2)
            for line in (ROOT / f"datasets/orders_batch{batch}.jsonl")
            .read_text(encoding="utf-8").splitlines() if line.strip()
        ]

    def transform(self, events):
        bronze = self.spark.createDataFrame(events, SCHEMA)
        runtime = Mock()
        runtime.table.return_value = bronze
        utils = Mock()
        utils.widgets.get.side_effect = {"catalog": "lab", "schema": "retail"}.__getitem__
        self.outputs = {}

        def writer(frame):
            sink = Mock()
            sink.format.return_value.mode.return_value.saveAsTable.side_effect = (
                lambda name: self.outputs.__setitem__(name, frame)
            )
            return sink

        # Capture only the storage boundary. Every transformation uses Spark.
        with patch.object(DataFrame, "write", property(writer)):
            runpy.run_path(str(NOTEBOOK), init_globals={
                "spark": runtime, "dbutils": utils, "display": lambda frame: None
            })
        runtime.table.assert_called_once_with(PREFIX + "bronze")
        silver = self.outputs[PREFIX + "silver"]
        self.assertEqual(silver.schema, bronze.schema)
        return silver, self.outputs[PREFIX + "quarantine"]

    def test_current_orders_and_replay(self):
        for events in (self.events, list(reversed(self.events)) + self.events):
            with self.subTest(rows=len(events)):
                silver, rejected = self.transform(events)
                rows = silver.orderBy("order_id").collect()
                self.assertEqual([(r.order_id, r.seq, r.amount) for r in rows],
                                 [("O001", 3, 110.0), ("O004", 1, 40.0)])
                self.assertEqual([r.order_id for r in rejected.collect()],
                                 ["O003"] * (len(events) // len(self.events)))

    def test_conflicting_sequence_blocks_silver(self):
        original = self.events[0]
        with self.assertRaisesRegex(AssertionError, "Conflicting sequence"):
            self.transform([original, dict(original, amount=999.0)])
        self.assertNotIn(PREFIX + "silver", self.outputs)

    def test_invalid_events_are_quarantined(self):
        invalid = [dict(self.events[0], **change) for change in (
            {"order_id": None}, {"op": None}, {"op": "X"},
            {"seq": None}, {"amount": None}, {"amount": -1.0}
        )]
        silver, rejected = self.transform(invalid)
        self.assertEqual(silver.count(), 0)
        self.assertCountEqual([r.asDict() for r in rejected.collect()], invalid)


if __name__ == "__main__":
    unittest.main()
