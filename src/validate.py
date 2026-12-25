from datetime import datetime

REQUIRED_FIELDS = [
    "order_id",
    "customer_id",
    "order_status",
    "order_purchase_timestamp"
]

TIMESTAMP_FIELDS = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

def validate_order(order):
    """
    Validate one order record.

    Returns:
        (True, None) if valid
        (False, reason) if invalid
    """
    for field in REQUIRED_FIELDS:
        value = order.get(field)

        if value is None or not value.strip():
            return False, f"Missing required field: {field}"

    for field in TIMESTAMP_FIELDS:
        value = order.get(field)


        if value is None or not value.strip():
            continue

        try:
            datetime.strptime(value, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return False, f"Invalid timestamp format: {field}"

    return True, None