from shipment_pipeline.validate import validate_shipments

def test_validate():

    shipments = [{
    "shipment_id": "SHP001",
    "order_id": "ORD001",
    "customer_name": "Ama Mensah",
    "origin_city": "Accra",
    "destination_city": "Kumasi",
    "dispatch_date": "2026-10-05",
    "delivery_date": "2026-10-07",
    "package_weight_kg": "5.50",
    "shipping_cost_ghs": "65.00",
    "delivery_status": "Delivered",
    "carrier": "SwiftHaul Ghana",
    "payment_status": "Paid"
    },

    {"shipment_id": "SHP0002",
    "order_id":"ORD03002",
    "customer_name":"Kwame Osei",
    "origin_city":"Tamale",
    "destination_city":"Accra",
    "dispatch_date":"2026-10-08",
    "delivery_date":"",
    "package_weight_kg":"12.75",
    "shipping_cost_ghs":"130.00",
    "delivery_status":"Arrived",
    "carrier":"NorthStar Logistics",
    "payment_status":"Unpaid"}]



    valid_shipments,invalid_shipments = validate_shipments(shipments)

    assert len(valid_shipments) == 1
    assert len(invalid_shipments) == 1

    assert valid_shipments[0]["shipment_id"] == "SHP001"
    assert invalid_shipments[0]["shipment_id"] == "SHP0002"
    assert invalid_shipments[0]["delivery_status"] == "Arrived"