from src.validate import validate_order

valid_order = {
    "order_id": "abc123",
    "customer_id": "cust123",
    "order_status": "delivered",
    "order_purchase_timestamp": "2017-10-02 10:56:33",
    "order_approved_at": "",
    "order_delivered_carrier_date": "",
    "order_delivered_customer_date": "",
    "order_estimated_delivery_date": "2017-10-10 00:00:00"
}

invalid_order = {
    "order_id": "",
    "customer_id": "cust123",
    "order_status": "delivered",
    "order_purchase_timestamp": "2017-10-02 10:56:33",
    "order_approved_at": "",
    "order_delivered_carrier_date": "",
    "order_delivered_customer_date": "",
    "order_estimated_delivery_date": ""
}

print("Valid order:", validate_order(valid_order))
print("Invalid order:", validate_order(invalid_order))