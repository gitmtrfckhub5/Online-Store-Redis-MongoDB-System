
from datetime import datetime, timedelta
from database import get_mongodb_connection


def get_activity_collection():
    # Get user activity collection
    database = get_mongodb_connection()
    return database["user_activity"]


def insert_demo_activity():
    # Insert demo activity if collection is empty
    collection = get_activity_collection()

    if collection.count_documents({}) > 0:
        print("User activity records already exist.")
        return

    activities = [
        {"user_id": "user1", "event_type": "login", "details": {"device": "Windows PC"}},
        {"user_id": "user1", "event_type": "view_product", "details": {"product_id": "1"}},
        {"user_id": "user1", "event_type": "add_to_cart", "details": {"product_id": "1", "quantity": 2}},
        {"user_id": "user1", "event_type": "logout", "details": {"duration": "15 minutes"}},
        {"user_id": "user2", "event_type": "login", "details": {"device": "Android"}},
        {"user_id": "user2", "event_type": "view_product", "details": {"product_id": "2"}},
        {"user_id": "user2", "event_type": "search", "details": {"query": "laptop"}},
        {"user_id": "user2", "event_type": "add_to_cart", "details": {"product_id": "2", "quantity": 1}},
        {"user_id": "user3", "event_type": "login", "details": {"device": "iPhone"}},
        {"user_id": "user3", "event_type": "view_product", "details": {"product_id": "3"}},
        {"user_id": "user3", "event_type": "purchase", "details": {"order_id": "1001"}},
        {"user_id": "user3", "event_type": "logout", "details": {"duration": "20 minutes"}},
        {"user_id": "user4", "event_type": "login", "details": {"device": "Windows PC"}},
        {"user_id": "user4", "event_type": "search", "details": {"query": "smartphone"}},
        {"user_id": "user4", "event_type": "view_product", "details": {"product_id": "4"}},
        {"user_id": "user4", "event_type": "purchase", "details": {"order_id": "1002"}},
        {"user_id": "user5", "event_type": "login", "details": {"device": "MacBook"}},
        {"user_id": "user5", "event_type": "view_product", "details": {"product_id": "5"}},
        {"user_id": "user5", "event_type": "add_to_cart", "details": {"product_id": "5", "quantity": 3}},
        {"user_id": "user5", "event_type": "logout", "details": {"duration": "10 minutes"}}
    ]

    now = datetime.now()

    for index, activity in enumerate(activities):
        activity["created_at"] = now - timedelta(minutes=index * 5)

    collection.insert_many(activities)
    print("20 demo activity records inserted.")


def add_activity(user_id, event_type, details):
    # Add a new activity event
    collection = get_activity_collection()

    activity = {
        "user_id": user_id,
        "event_type": event_type,
        "created_at": datetime.now(),
        "details": details
    }

    collection.insert_one(activity)
    print("Activity added successfully.")


def get_user_activity(user_id):
    # Get activity history for a specific user
    collection = get_activity_collection()

    return list(collection.find(
        {"user_id": user_id}
    ).sort("created_at", -1))


def get_activity_by_type(event_type):
    # Search activity by event type
    collection = get_activity_collection()

    return list(collection.find({
        "event_type": event_type
    }))


def get_activity_by_date(start_date, end_date):
    # Filter activity by date range
    collection = get_activity_collection()

    return list(collection.find({
        "created_at": {
            "$gte": start_date,
            "$lte": end_date
        }
    }))


def count_activity_by_type():
    # Count events grouped by type
    collection = get_activity_collection()

    return list(collection.aggregate([
        {
            "$group": {
                "_id": "$event_type",
                "total": {"$sum": 1}
            }
        },
        {"$sort": {"total": -1}}
    ]))
