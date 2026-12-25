
from datetime import datetime
from bson import ObjectId
from database import get_mongodb_connection


def get_reviews_collection():
    # Get reviews collection from MongoDB
    database = get_mongodb_connection()
    return database["reviews"]


def insert_demo_reviews():
    # Insert demo reviews if collection is empty
    collection = get_reviews_collection()

    if collection.count_documents({}) > 0:
        print("MongoDB reviews already exist.")
        return

    products = get_mongodb_connection()["products"]
    product_list = list(products.find())

    if len(product_list) < 5:
        print("Not enough products to create demo reviews.")
        return

    reviews = [
        {"product_id": product_list[0]["_id"], "user_id": "user1", "rating": 5, "comment": "Excellent laptop!"},
        {"product_id": product_list[0]["_id"], "user_id": "user2", "rating": 4, "comment": "Good performance."},
        {"product_id": product_list[1]["_id"], "user_id": "user3", "rating": 5, "comment": "Very fast laptop."},
        {"product_id": product_list[1]["_id"], "user_id": "user4", "rating": 3, "comment": "Average quality."},
        {"product_id": product_list[2]["_id"], "user_id": "user5", "rating": 4, "comment": "Good value for money."},
        {"product_id": product_list[3]["_id"], "user_id": "user1", "rating": 5, "comment": "Great smartphone."},
        {"product_id": product_list[3]["_id"], "user_id": "user6", "rating": 4, "comment": "Nice camera."},
        {"product_id": product_list[4]["_id"], "user_id": "user7", "rating": 2, "comment": "Not satisfied."},
        {"product_id": product_list[4]["_id"], "user_id": "user8", "rating": 5, "comment": "Amazing product."},
        {"product_id": product_list[2]["_id"], "user_id": "user9", "rating": 4, "comment": "I recommend it."}
    ]

    for review in reviews:
        review["created_at"] = datetime.now()

    collection.insert_many(reviews)
    print("10 demo reviews inserted into MongoDB.")


def add_review(product_id, user_id, rating, comment):
    # Add a new product review
    collection = get_reviews_collection()

    review = {
        "product_id": ObjectId(product_id),
        "user_id": user_id,
        "rating": rating,
        "comment": comment,
        "created_at": datetime.now()
    }

    collection.insert_one(review)
    print("Review added successfully.")


def get_product_reviews(product_id):
    # Get reviews for a specific product
    collection = get_reviews_collection()

    return list(collection.find({
        "product_id": ObjectId(product_id)
    }))


def get_high_rated_reviews():
    # Get reviews with rating 4 or higher
    collection = get_reviews_collection()

    return list(collection.find({
        "rating": {"$gte": 4}
    }))


def update_review(review_id, new_comment):
    # Update review text
    collection = get_reviews_collection()

    result = collection.update_one(
        {"_id": ObjectId(review_id)},
        {"$set": {"comment": new_comment}}
    )

    if result.modified_count > 0:
        print("Review updated successfully.")
    else:
        print("Review not found or comment was not changed.")


def delete_review(review_id):
    # Delete a review
    collection = get_reviews_collection()

    result = collection.delete_one({
        "_id": ObjectId(review_id)
    })

    if result.deleted_count > 0:
        print("Review deleted successfully.")
    else:
        print("Review not found.")


def get_average_product_rating(product_id):
    # Calculate average rating for a product
    collection = get_reviews_collection()

    result = list(collection.aggregate([
        {"$match": {"product_id": ObjectId(product_id)}},
        {
            "$group": {
                "_id": "$product_id",
                "average_rating": {"$avg": "$rating"}
            }
        }
    ]))

    if result:
        return round(result[0]["average_rating"], 2)

    return 0
