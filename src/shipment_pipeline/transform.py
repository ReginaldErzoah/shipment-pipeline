from datetime import datetime 

def transform_shipments(shipments: list[dict[str,str]]) -> list[dict[str,str | float | datetime]]:

    transformed_shipments = []

    for shipment in shipments:
        shipment = {
                "shipment_id": shipment["shipment_id"].strip(),
                "order_id": shipment["order_id"].strip(),
                "customer_name": shipment["customer_name"].strip(),
                "origin_city": shipment["origin_city"].strip(),
                "destination_city": shipment["destination_city"].strip(),
                "dispatch_date": datetime.strptime(shipment["dispatch_date"],"%Y-%m-%d"),
                "delivery_date": datetime.strptime(shipment["delivery_date"],"%Y-%m-%d") if shipment["delivery_date"].strip() else "",
                "package_weight_kg":float(shipment["package_weight_kg"].strip()),
                "shipping_cost_ghs":float(shipment["shipping_cost_ghs"].strip()),
                "delivery_status":shipment["delivery_status"].strip(),
                "carrier": shipment["carrier"].strip(),
                "payment_status":shipment["payment_status"].strip(),
                }

        transformed_shipments.append(shipment)
    return transformed_shipments