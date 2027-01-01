from datetime import datetime
from shipment_pipeline.transform import transform_shipments


def test_tansform_shipments():

    shipments = [
        {
        "shipment_id": "SHP001",
        "order_id": "ORD001",
        "customer_name": "  Ama Mensah  ",
        "origin_city": " Accra ",
        "destination_city": " Kumasi ",
        "dispatch_date": "2026-10-05",
        "delivery_date": "2026-10-07",
        "package_weight_kg": "5.50",
        "shipping_cost_ghs": "65.00",
        "delivery_status": "Delivered",
        "carrier":"SwiftHaul Ghana",
        "payment_status": "Paid"
        },
        {
        "shipment_id": "SHP002",
        "order_id": "ORD002",
        "customer_name": " Kwame Osei ",
        "origin_city": " Tamale ",
        "destination_city": " Accra ",
        "dispatch_date": "2026-10-08",
        "delivery_date": "",
        "package_weight_kg": "12.75",
        "shipping_cost_ghs": "130.00",
        "delivery_status": "In Transit",
        "carrier":"NorthStar Logistics",
        "payment_status": "Unpaid"
        }]

    transformed_shipments = transform_shipments(shipments)

    assert len(transformed_shipments) == 2

    assert shipments[0]["customer_name"] == "  Ama Mensah  "

    assert transformed_shipments[0]["customer_name"] == "Ama Mensah"

    assert isinstance(transformed_shipments[0]["package_weight_kg"], float)
    assert isinstance(transformed_shipments[0]["shipping_cost_ghs"], float)
    assert transformed_shipments[0]["package_weight_kg"] == 5.50
    assert transformed_shipments[0]["shipping_cost_ghs"] == 65.00

    assert isinstance(transformed_shipments[0]["delivery_date"],datetime)
    assert isinstance(transformed_shipments[1]["dispatch_date"],datetime)
    assert transformed_shipments[1]["delivery_date"] == ""