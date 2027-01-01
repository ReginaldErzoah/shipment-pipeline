import csv
from pathlib import Path
from datetime import datetime

from shipment_pipeline.load import load_shipments


def test_load_shipments(tmp_path: Path) -> None:

    file_path = tmp_path/"processed_shipments.csv"

    shipments = [
        {
        "shipment_id": "SHP001",
        "order_id": "ORD001",
        "customer_name": "Ama Mensah",
        "origin_city": "Accra",
        "destination_city": "Kumasi",
        "dispatch_date": datetime(2026, 10, 5),
        "delivery_date": datetime(2026, 10, 7),
        "package_weight_kg": 5.50,
        "shipping_cost_ghs": 65.00,
        "delivery_status": "Delivered",
        "carrier":"SwiftHaul Ghana",
        "payment_status": "Paid"
        },
        {
        "shipment_id": "SHP002",
        "order_id": "ORD002",
        "customer_name": "Kwame Osei",
        "origin_city": "Tamale",
        "destination_city": "Accra",
        "dispatch_date": datetime(2026, 10, 8),
        "delivery_date": "",
        "package_weight_kg": 12.75,
        "shipping_cost_ghs": 130.00,
        "delivery_status": "In Transit",
        "carrier":"NorthStar Logistics",
        "payment_status": "Unpaid"
        }]

    load_shipments(shipments,file_path)

    loaded_shipment = []

    with file_path.open("r",encoding="utf-8",newline="") as file:
        reader = csv.DictReader(file)

        for record in reader:
            loaded_shipment.append(record)

    assert len(loaded_shipment) == 2
    assert loaded_shipment[0]["dispatch_date"] == "2026-10-05"
    assert loaded_shipment[1]["delivery_date"] == ""
    assert loaded_shipment[1]["carrier"] == "NorthStar Logistics"
    assert set(loaded_shipment[0].keys()) == set(shipments[0].keys())


