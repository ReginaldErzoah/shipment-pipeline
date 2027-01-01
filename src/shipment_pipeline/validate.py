from datetime import datetime 


def validate_shipments(shipments: list[dict[str,str]]) -> tuple[list[dict[str,str]],list[dict[str,str]]]:

    valid_shipments = []
    invalid_shipments = []

    required_fields = [
        "shipment_id",
        "order_id",
        "customer_name",
        "origin_city",
        "destination_city",
        "dispatch_date",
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

        try:
            dispatch_date = datetime.strptime(shipment["dispatch_date"],"%Y-%m-%d")
        except ValueError:
            invalid_shipments.append(shipment)
            continue

        if shipment["delivery_date"].strip():
    
            try:
                delivery_date = datetime.strptime(shipment["delivery_date"],"%Y-%m-%d")
            except ValueError:
                invalid_shipments.append(shipment)
                continue

            if delivery_date < dispatch_date:
                invalid_shipments.append(shipment)
                continue

        if shipment["delivery_status"] not in ["Delivered", "In Transit", "Pending", "Cancelled"]:
            invalid_shipments.append(shipment)
            continue

        if shipment["payment_status"] not in ["Paid", "Unpaid", "Refunded"]:
            invalid_shipments.append(shipment)
            continue

        if shipment["delivery_status"] == "Delivered" and not shipment["delivery_date"].strip():
            invalid_shipments.append(shipment)
            continue

        if shipment["delivery_status"] == "In Transit" and shipment["delivery_date"].strip():
            invalid_shipments.append(shipment)
            continue

        valid_shipments.append(shipment)


    return valid_shipments,invalid_shipments