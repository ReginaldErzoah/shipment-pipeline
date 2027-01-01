import csv
from pathlib import Path

from shipment_pipeline.extract import extract_shipments


def test_extract_shipments(tmp_path: Path) -> list[dict[str, str]]:

    file_path = tmp_path / "shipments.csv"

    fieldnames = [
        "shipment_id",
        "order_id",
        "customer_name",
        "origin_city",
        "destination_city",
        "dispatch_date",
        "delivery_date",
        "package_weight_kg",
        "shipping_cost_ghs",
        "delivery_status",
        "carrier",
        "payment_status",
    ]

    with file_path.open("w",encoding="utf-8",newline="") as file:
        writer = csv.DictWriter(file,fieldnames=fieldnames)

        writer.writeheader()
        writer.writerow({"shipment_id": "SHP0001",
                "order_id":"ORD03001",
                "customer_name":"Ama Mensah",
                "origin_city":"Accra",
                "destination_city":"Kumasi",
                "dispatch_date":"2026-10-05",
                "delivery_date":"2026-10-07",
                "package_weight_kg":"5.50",
                "shipping_cost_ghs":"65.00",
                "delivery_status":"Delivered",
                "carrier":"SwiftHaul Ghana",
                "payment_status":"Paid"})

        writer.writerow({"shipment_id": "SHP0002",
                        "order_id":"ORD03002",
                        "customer_name":"Kwame Osei",
                        "origin_city":"Tamale",
                        "destination_city":"Accra",
                        "dispatch_date":"2026-10-08",
                        "delivery_date":"",
                        "package_weight_kg":"12.75",
                        "shipping_cost_ghs":"130.00",
                        "delivery_status":"In Transit",
                        "carrier":"NorthStar Logistics",
                        "payment_status":"Unpaid"})

