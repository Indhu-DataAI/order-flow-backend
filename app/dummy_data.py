# app/dummy_data.py
dummy_orders = {
    "clientInfo": {
        "organizationName": "Example Corp",
        "senderName": "John Doe",
        "address": "123 Example St, Example City, EX 12345",
        "GSTIN": "EX123456789",
        "date": "2023-10-01"
    },
    "orderDetails": [
        {
            "itemDescription": "Widget A",
            "itemCode": "WIDGET_A",
            "materialCode": "MAT_A",
            "orderQuantity": 10,
            "pricePerUnit": 15.0,
            "totalPrice": 150.0,
            "taxes": 15.0,
            "deliveryRequest": "2023-10-10",
            "paymentTerms": "Net 30"
        }
    ]
}

dummy_status = {
    "order_1": "pending",
    "order_2": "completed",
    "order_3": "failed"
}