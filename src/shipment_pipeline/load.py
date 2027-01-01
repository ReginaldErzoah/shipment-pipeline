import csv
from pathlib import Path



def load_shipments(shipments: list[dict[str, str | float]], file_path:Path):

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
        writer.writerows(shipments)