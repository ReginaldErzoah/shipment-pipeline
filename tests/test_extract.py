import csv
from pathlib import Path

from shipment_pipeline.extract import extract_shipments


def test_extract_shipments(tmp_path:Path) -> list[dict[str,str]]:

    file_path = tmp_path/"shipments.csv"

    fieldnames = ["shipment_id","order_id","customer_name","origin_city","destination_city","dispatch_date","delivery_date","package_weight_kg","shipping_cost_ghs","delivery_status","carrier","payment_status"]