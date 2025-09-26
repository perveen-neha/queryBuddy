from langchain.tools import tool

@tool
def check_order_status(order_id: str) -> str:
    """
    Checks the status of a specific customer order.
    It requires a single string argument: the 'order_id'.
    Use this tool whenever a user asks about the status of their order.
    """
    # In a real application, this would query a database.
    # For this project, we'll use a simple dictionary as dummy data.
    order_statuses = {
        "123": "Your order has been shipped and is expected to arrive in 3-5 business days.",
        "456": "Your order is still being processed and should ship soon.",
        "789": f"Your order was delivered on September 10, 2025.",
    }

    # Return the status or a default message if the order ID is not found.
    return order_statuses.get(order_id, f"Order ID '{order_id}' not found.")

# You can test the tool directly by running this file
if __name__ == "__main__":
    print("Testing the custom tool...")
    print(f"Status for order 456: {check_order_status.invoke('456')}")
    print(f"Status for order 999: {check_order_status.invoke('999')}")