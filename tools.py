from typing import Optional
from mock_db import CUSTOMERS_DB, PRODUCTS_DB, ORDERS_DB, REFUNDS_DB

def get_customer_info(customer_id : int) -> Optional[dict]:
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

