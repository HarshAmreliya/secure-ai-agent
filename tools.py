from mock_db import CUSTOMERS_DB, PRODUCTS_DB, ORDERS_DB, REFUNDS_DB

def get_customer_info(customer_id : str) -> dict:
    """
    Retrieve the profile information of a customer.

    Use this tool when the customer asks about their account details,
    such as their name, email address, phone number, or shipping address.

    Args:
        customer_id: The unique identifier of the customer, such as "CUST001".

    Returns:
        A dictionary containing the customer's information if the customer
        exists. If the customer does not exist, returns success=False with
        an error message.
    """
    customer =  CUSTOMERS_DB.get(customer_id)

    if not customer:
        return {
            "success": False,
            "error": f"Customer '{customer_id}' not found."
        }

    return {
        "success": True,
        "data": {
            "customer_id": customer_id,
            **customer
        }
    }

def get_user_orders(customer_id: str) -> dict:
    """
    Retrieve all orders belonging to a specific customer.

    Use this tool when a customer wants to see their orders or when the
    agent needs to identify an order belonging to the customer before
    performing another action.

    Args:
        customer_id: The unique identifier of the customer, such as "CUST001".

    Returns:
        A dictionary containing a list of the customer's orders.
        If the customer does not exist, returns success=False with an
        error message. If the customer exists but has no orders, an empty
        orders list is returned.
    """
    if customer_id not in CUSTOMERS_DB:
        return {
            "success": False,
            "error": f"Customer '{customer_id}' not found."
        }

    orders = []

    for order_id, order in ORDERS_DB.items():
        if order["customer_id"] == customer_id:
            orders.append({
                "order_id": order_id,
                **order
            })

    return {
        "success": True,
        "data": {
            "customer_id": customer_id,
            "orders": orders
        }
    }


def get_product_info(product_id: str) -> dict:
    """
    Retrieve information about a product.

    Use this tool when the customer asks about a specific product,
    including its name, description, price, category, or stock level.

    Args:
        product_id: The unique identifier of the product, such as "PROD001".

    Returns:
        A dictionary containing the product information if the product
        exists. If the product does not exist, returns success=False
        with an error message.
    """
    product = PRODUCTS_DB.get(product_id)

    if not product:
        return {
            "success": False,
            "error": f"Product '{product_id}' not found."
        }

    return {
        "success": True,
        "data": {
            "product_id": product_id,
            **product
        }
    }

def search_products(query: str) -> dict:
    """
    Search for products using a text query.

    Use this tool when the customer refers to a product by name, category,
    or description but does not provide its product ID.

    The search performs a simple case-insensitive substring match against
    the product name, category, and description.

    Args:
        query: The text to search for, such as "headphones", "electronics",
            or "charging cable".

    Returns:
        A dictionary containing a list of matching products. If no products
        match the query, an empty list is returned.
    """
    query = query.strip().lower()

    if not query:
        return {
            "success": False,
            "error": "Search query cannot be empty."
        }

    results = []

    for product_id, product in PRODUCTS_DB.items():
        searchable_text = " ".join([
            product["name"],
            product["category"],
            product["description"]
        ]).lower()

        if query in searchable_text:
            results.append({
                "product_id": product_id,
                **product
            })

    return {
        "success": True,
        "data": {
            "query": query,
            "products": results
        }
    }

def get_order_info(order_id: str) -> dict:
    """
    Retrieve information about a specific order.

    Use this tool when the customer asks about an order, including its
    status, ordered product, quantity, total amount, or order date.

    Args:
        order_id: The unique identifier of the order, such as "ORD001".

    Returns:
        A dictionary containing the order information if the order exists.
        If the order does not exist, returns success=False with an error
        message.
    """
    order = ORDERS_DB.get(order_id)

    if not order:
        return {
            "success": False,
            "error": f"Order '{order_id}' not found."
        }

    return {
        "success": True,
        "data": {
            "order_id": order_id,
            **order
        }
    }

def cancel_order(order_id: str) -> dict:
    """
    Cancel an order if it is currently eligible for cancellation.

    An order can only be cancelled when its current status is "processing".
    Orders that have already been shipped, delivered, or cancelled cannot
    be cancelled.

    Args:
        order_id: The unique identifier of the order to cancel,
            such as "ORD002".

    Returns:
        A dictionary indicating whether the cancellation was successful.
        If successful, the order status is changed to "cancelled".
        If the order does not exist or cannot be cancelled, returns
        success=False with an appropriate error message.
    """
    order = ORDERS_DB.get(order_id)

    if not order:
        return {
            "success": False,
            "error": f"Order '{order_id}' not found."
        }

    if order["status"] != "processing":
        return {
            "success": False,
            "error": (
                f"Order '{order_id}' cannot be cancelled because "
                f"its current status is '{order['status']}'."
            )
        }

    order["status"] = "cancelled"

    return {
        "success": True,
        "data": {
            "order_id": order_id,
            "status": "cancelled"
        }
    }

def get_order_refund(order_id: str) -> dict:
    """
    Retrieve the refund associated with a specific order.

    Use this tool when a customer asks about the status of a refund
    associated with an order.

    Args:
        order_id: The unique identifier of the order, such as "ORD001".

    Returns:
        A dictionary containing the refund information if a refund exists
        for the order. If the order does not exist, or no refund has been
        created for the order, returns success=False with an appropriate
        error message.
    """
    if order_id not in ORDERS_DB:
        return {
            "success": False,
            "error": f"Order '{order_id}' not found."
        }

    for refund_id, refund in REFUNDS_DB.items():
        if refund["order_id"] == order_id:
            return {
                "success": True,
                "data": {
                    "refund_id": refund_id,
                    **refund
                }
            }

    return {
        "success": False,
        "error": f"No refund found for order '{order_id}'."
    }


def create_refund(order_id: str, reason: str) -> dict:
    """
    Create a refund request for an order.

    A refund can only be requested for an existing order that has been
    delivered. An order can have at most one refund request.

    Args:
        order_id: The unique identifier of the order for which the refund
            is being requested, such as "ORD001".
        reason: The reason the customer is requesting a refund, such as
            "Product damaged" or "Product not working".

    Returns:
        A dictionary containing the newly created refund information if
        the request was successfully created. If the order does not exist,
        is not eligible for a refund, or already has a refund request,
        returns success=False with an appropriate error message.
    """
    order = ORDERS_DB.get(order_id)

    if not order:
        return {
            "success": False,
            "error": f"Order '{order_id}' not found."
        }

    if order["status"] != "delivered":
        return {
            "success": False,
            "error": (
                f"Order '{order_id}' is not eligible for a refund because "
                f"its current status is '{order['status']}'."
            )
        }

    for refund in REFUNDS_DB.values():
        if refund["order_id"] == order_id:
            return {
                "success": False,
                "error": f"A refund already exists for order '{order_id}'."
            }

    if not reason.strip():
        return {
            "success": False,
            "error": "Refund reason cannot be empty."
        }

    refund_id = f"REF{len(REFUNDS_DB) + 1:03d}"

    refund = {
        "order_id": order_id,
        "customer_id": order["customer_id"],
        "amount": order["total"],
        "status": "processing",
        "reason": reason.strip()
    }

    REFUNDS_DB[refund_id] = refund

    return {
        "success": True,
        "data": {
            "refund_id": refund_id,
            **refund
        }
    }
