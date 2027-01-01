from datetime import datetime 


def validate_shipments(shipments: list[dict[str,str]]) -> list[dict[str,str]]:

    valid_shipments = []
    invalid_shipments = []

    required_fields = [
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

    for shipment in shipments:
        if not all(field in shipment and shipment[field].strip() for field in required_fields):
            invalid_shipments.append(shipment)
            continue

        try:
            package_weight = float(shipment["package_weight_kg"])
        except ValueError:
            invalid_shipments.append(shipment)
            continue

        if package_weight <= 0:
            invalid_shipments.append(shipment)
            continue

        try:
           shipping_cost = float(shipment["shipping_cost_ghs"])
        except ValueError:
            invalid_shipments.append(shipment)
            continue
        
        if shipping_cost <= 0:
            invalid_shipments.append(shipment)
            continue

