import json
from datetime import datetime
from bson import ObjectId
from database import get_mongodb_connection, get_redis_connection


# Cache expiration time: 15 minutes
RECOMMENDATION_TTL = 900

# Redis key prefix
RECOMMENDATION_PREFIX = "online_store_system:recommendations:"


def get_recommendations_collection():
    # Get recommendations collection
    database = get_mongodb_connection()
    return database["recommendations"]


def insert_demo_recommendations():
    # Insert demo recommendations if collection is empty
    collection = get_recommendations_collection()

    if collection.count_documents({}) > 0:
        print("MongoDB recommendations already exist.")
        return

    products = get_mongodb_connection()["products"]
    product_list = list(products.find().limit(5))

    if len(product_list) < 5:
        print("Not enough products to create recommendations.")
        return

    recommendations = [
        {
            "user_id": "user1",
            "recommended_products": [
                {
                    "product_id": str(product["_id"]),
                    "name": product["name"],
                    "price": product["price"]
                }
                for product in product_list[:3]
            ],
            "updated_at": datetime.now()
        },
        {
            "user_id": "user2",
            "recommended_products": [
                {
                    "product_id": str(product["_id"]),
                    "name": product["name"],
                    "price": product["price"]
                }
                for product in product_list[2:5]
            ],
            "updated_at": datetime.now()
        }
    ]

    collection.insert_many(recommendations)
    print("Demo recommendations inserted into MongoDB.")


def get_user_recommendations(user_id):
    # Get recommendations from Redis cache first
    redis_client = get_redis_connection()
    cache_key = f"{RECOMMENDATION_PREFIX}{user_id}"

    cached_data = redis_client.get(cache_key)

    if cached_data:
        print("Data source: Redis")
        return json.loads(cached_data)

    # If cache is empty, get recommendations from MongoDB
    collection = get_recommendations_collection()
    recommendation = collection.find_one({"user_id": user_id})

    if recommendation is None:
        print("Recommendations not found.")
        return None

    result = {
        "user_id": recommendation["user_id"],
        "recommended_products": recommendation["recommended_products"],
        "updated_at": recommendation["updated_at"].isoformat()
    }

    # Save recommendations in Redis for 15 minutes
    redis_client.setex(
        cache_key,
        RECOMMENDATION_TTL,
        json.dumps(result)
    )

    print("Data source: MongoDB")
    return result


def update_user_recommendations(user_id, recommended_products):
    # Update recommendations in MongoDB
    collection = get_recommendations_collection()

    collection.update_one(
        {"user_id": user_id},
        {
            "$set": {
                "recommended_products": recommended_products,
                "updated_at": datetime.now()
            }
        },
        upsert=True
    )

    # Remove old cached recommendations
    redis_client = get_redis_connection()
    cache_key = f"{RECOMMENDATION_PREFIX}{user_id}"
    redis_client.delete(cache_key)

    print("Recommendations updated successfully.")
    print("Old Redis cache deleted.")