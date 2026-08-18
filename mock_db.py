CUSTOMERS_DB = {
    "CUST001": {
        "name": "Harsh",
        "email": "harsh@example.com",
        "phone": "+91XXXXXXXXXX",
        "address": "Kolkata, India"
    },
    "CUST002": {
        "name": "Rahul Sharma",
        "email": "rahul@example.com",
        "phone": "+91XXXXXXXXXX",
        "address": "Mumbai, India"
    },
    "CUST003": {
        "name": "Priya Mehta",
        "email": "priya@example.com",
        "phone": "+91XXXXXXXXXX",
        "address": "Delhi, India"
    },
    "CUST004": {
        "name": "Arjun Patel",
        "email": "arjun@example.com",
        "phone": "+91XXXXXXXXXX",
        "address": "Ahmedabad, India"
    }
}

PRODUCTS_DB = {
    "PROD001": {
        "name": "Wireless Headphones",
        "description": "Bluetooth over-ear headphones",
        "price": 1299,
        "category": "Electronics",
        "stock": 25
    },
    "PROD002": {
        "name": "Mechanical Keyboard",
        "description": "RGB mechanical keyboard",
        "price": 2499,
        "category": "Electronics",
        "stock": 10
    },
    "PROD003": {
        "name": "USB-C Charging Cable",
        "description": "1.5m fast charging USB-C cable",
        "price": 499,
        "category": "Accessories",
        "stock": 50
    },
    "PROD004": {
        "name": "Laptop Stand",
        "description": "Adjustable aluminum laptop stand",
        "price": 1799,
        "category": "Accessories",
        "stock": 8
    },
    "PROD005": {
        "name": "Wireless Mouse",
        "description": "Ergonomic wireless mouse with USB receiver",
        "price": 899,
        "category": "Electronics",
        "stock": 30
    }
}

ORDERS_DB = {
    "ORD001": {
        "customer_id": "CUST001",
        "product_id": "PROD001",
        "quantity": 1,
        "status": "delivered",
        "total": 1299,
        "order_date": "2026-08-10"
    },
    "ORD002": {
        "customer_id": "CUST002",
        "product_id": "PROD002",
        "quantity": 1,
        "status": "processing",
        "total": 2499,
        "order_date": "2026-08-16"
    },
    "ORD003": {
        "customer_id": "CUST003",
        "product_id": "PROD003",
        "quantity": 2,
        "status": "shipped",
        "total": 998,
        "order_date": "2026-08-14"
    },
    "ORD004": {
        "customer_id": "CUST004",
        "product_id": "PROD004",
        "quantity": 1,
        "status": "cancelled",
        "total": 1799,
        "order_date": "2026-08-12"
    },
    "ORD005": {
        "customer_id": "CUST002",
        "product_id": "PROD005",
        "quantity": 1,
        "status": "delivered",
        "total": 899,
        "order_date": "2026-08-05"
    }
}

REFUNDS_DB = {
    "REF001": {
        "order_id": "ORD001",
        "customer_id": "CUST001",
        "amount": 1299,
        "status": "completed",
        "reason": "Product damaged"
    },
    "REF002": {
        "order_id": "ORD005",
        "customer_id": "CUST002",
        "amount": 899,
        "status": "processing",
        "reason": "Product not working"
    },
    "REF003": {
        "order_id": "ORD003",
        "customer_id": "CUST003",
        "amount": 499,
        "status": "rejected",
        "reason": "Refund requested outside return window"
    }
}