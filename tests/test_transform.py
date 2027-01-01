from shipment_pipeline.transform import transform_shipments


def test_tansform_shipment():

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
        "payment_status": "Unpaid"
        },
        {
        "shipment_id": "SHP003",
        "order_id": "ORD003",
        "customer_name": " Abena Owusu ",
        "origin_city": " Kumasi ",
        "destination_city": " Takoradi ",
        "dispatch_date": "2026-10-10",
        "delivery_date": "2026-10-13",
        "package_weight_kg": "3.20",
        "shipping_cost_ghs": "48.50",
        "delivery_status": "Delivered",
        "payment_status": "Paid"
        }]

    transformed_shipments = transform_shipments(shipments)

    assert len(transformed_shipments) == 3
    assert transformed_shipments[0]["customer_name"] == "Ama Mensah"
    assert transformed_shipments[0]["package_weight_kg"] == 5.50
    assert transformed_shipments[0]["shipping_cost_ghs"] == 65.00