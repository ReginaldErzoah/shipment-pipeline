import csv
from pathlib import Path
from datetime import datetime


def load_shipments(shipments: list[dict[str,str|float|datetime]], file_path:Path) -> None:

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

    csv_shipments = []

    for shipment in shipments:
        csv_shipment = shipment.copy()

        if isinstance(shipment["dispatch_date"],datetime):
            csv_shipment["dispatch_date"] = shipment["dispatch_date"].strftime("%Y-%m-%d")

        if isinstance(shipment["delivery_date"],datetime):
            csv_shipment["delivery_date"] = shipment["delivery_date"].strftime("%Y-%m-%d")

        csv_shipments.append(csv_shipment)

    with file_path.open("w",encoding="utf-8",newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(csv_shipments)