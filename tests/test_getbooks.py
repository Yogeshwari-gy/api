import pytest
import uuid

from apilearn import response
from post import header  # <-- you can remove this if not used
from project.Utils.apis import apis

@pytest.fixture(scope='module')
def api_client():
    return apis()

def test_getbooks_validation(api_client):
    response = api_client.get('books')
    assert response.status_code == 200
    print(response.json())

def test_getsinglebook(api_client):
    response1 = api_client.get('books/1')
    assert response1.status_code == 200
    print(response1.json())

# def test_register_api_client(api_client):
#     payload = {
#         "clientName": "Yogeshwari",
#         "clientEmail": "yoger4i1820@example.com"
#     }
#
#     headers = {
#         "Content-Type": "application/json"
#     }
#
#     response = api_client.post('api-clients', payload, headers=headers)
#
#     assert response.status_code == 201
#     print("Token:", response.json()["accessToken"])

def test_place_order(api_client):
    if not api_client.token:
        unique_email = f"yogeshwari+{uuid.uuid4().hex[:6]}@example.com"
        register_response=api_client.register_client("Yogeshwari", unique_email)
    # Get from previous step
        assert register_response.status_code == 201, "Registration failed"
        assert api_client.token is not None, "Token was not set"
    payload = {
        "bookId": 1,
        "customerName": "Yogeshwari"
    }
    response_post = api_client.post('orders', payload)

    assert response_post.status_code == 201, f"Unexpected status: {response_post.status_code}"
    print("Order placed successfully, order ID:", response_post.json().get("orderId"))
    response_data = response_post.json()
    order_id = response_data.get("orderId")
    assert order_id is not None, "Order ID not found in response"
    print("Token before GET order:", api_client.token)


    # Step 3: Get the order details
    order_details_response = api_client.get_order(f"orders/{order_id}")
    # assert order_details_response.status_code == 200, "Failed to get order details"

    order_details = order_details_response.json()
    print("Order Details:", order_details)

    # Optional assertions to validate order details
    assert str(order_details["id"]) == str(order_id)
    assert order_details["customerName"] == "Yogeshwari"

def test_delete(api_client):
    if not api_client.token:
        unique_email = f"yogeshwari+{uuid.uuid4().hex[:6]}@example.com"
        delete_response=api_client.register_client("Yogeshwari", unique_email)
        assert delete_response.status_code==201

    payload = {
            "bookId": 1,
            "customerName": "Yogeshwari"
        }

    response = api_client.post("orders", payload)
    assert response.status_code == 201

    order_id = response.json().get("orderId")
    assert order_id is not None

        # Step 2: Cancel the order
    cancel_response = api_client.delete(f"orders/{order_id}")
    assert cancel_response.status_code == 204, f"Cancel failed: {cancel_response.status_code}"

    print("🗑️ Order cancelled successfully:", order_id)

    test_getsinglebook(api_client)

