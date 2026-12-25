from datetime import datetime
from bson import ObjectId
from database import get_mongodb_connection


def get_orders_collection():
    # Get orders collection
    database = get_mongodb_connection()
    return database["orders"]


def insert_demo_orders():
    # Insert demo orders if collection is empty
    collection = get_orders_collection()

    if collection.count_documents({}) > 0:
        print("MongoDB orders already exist.")
        return

    orders = [
        {
            "customer": {
                "customer_id": "user1",
                "name": "Ivan Petrenko",
                "email": "ivan@example.com"
            },
            "items": [
                {
                    "product_name": "Laptop Lenovo",
                    "quantity": 1,
                    "price": 1100
                },
                {
                    "product_name": "Wireless Mouse",
                    "quantity": 2,
                    "price": 250
                }
            ],
            "shipping": {
                "city": "Kyiv",
                "address": "Main Street 10",
                "delivery_method": "Courier"
            },
            "status": "processing",
            "created_at": datetime.now()
        },
        {
            "customer": {
                "customer_id": "user2",
                "name": "Anna Kovalenko",
                "email": "anna@example.com"
            },
            "items": [
                {
                    "product_name": "Smartphone Samsung",
                    "quantity": 1,
                    "price": 1200
                }
            ],
            "shipping": {
                "city": "Lviv",
                "address": "Green Street 5",
                "delivery_method": "Post"
            },
            "status": "completed",
            "created_at": datetime.now()
        },
        {
            "customer": {
                "customer_id": "user1",
                "name": "Ivan Petrenko",
                "email": "ivan@example.com"
            },
            "items": [
                {
                    "product_name": "Keyboard Logitech",
                    "quantity": 2,
                    "price": 150
                }
            ],
            "shipping": {
                "city": "Kyiv",
                "address": "Main Street 10",
                "delivery_method": "Courier"
            },
            "status": "new",
            "created_at": datetime.now()
        }
    ]

    collection.insert_many(orders)
    print("3 demo orders inserted into MongoDB.")


def create_order(customer, items, shipping):
    # Create a new order
    collection = get_orders_collection()

    order = {
        "customer": customer,
        "items": items,
        "shipping": shipping,
        "status": "new",
        "created_at": datetime.now()
    }

    result = collection.insert_one(order)

    print("Order created successfully!")
    print(f"Order ID: {result.inserted_id}")

    return str(result.inserted_id)


def get_orders_by_customer(customer_id):
    # Find orders by customer ID
    collection = get_orders_collection()

    return list(collection.find({
        "customer.customer_id": customer_id
    }))


def get_orders_by_status(status):
    # Find orders by status
    collection = get_orders_collection()

    return list(collection.find({
        "status": status
    }))


def update_order_status(order_id, new_status):
    # Update order status
    collection = get_orders_collection()

    result = collection.update_one(
        {"_id": ObjectId(order_id)},
        {"$set": {"status": new_status}}
    )

    if result.modified_count > 0:
        print("Order status updated successfully.")
    else:
        print("Order not found or status was not changed.")


def calculate_order_total(order_id):
    # Calculate total order price
    collection = get_orders_collection()

    order = collection.find_one({
        "_id": ObjectId(order_id)
    })

    if not order:
        print("Order not found.")
        return 0

    total = sum(
        item["quantity"] * item["price"]
        for item in order["items"]
    )

    return round(total, 2)