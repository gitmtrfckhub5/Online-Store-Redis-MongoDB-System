
from database import get_redis_connection


POPULARITY_KEY = "online_store_system:product_popularity"


def add_product_rating(product_id, rating):
    # Add or update product rating
    redis_client = get_redis_connection()

    redis_client.zadd(
        POPULARITY_KEY,
        {str(product_id): float(rating)}
    )

    print(f"Product {product_id} rating saved: {rating}")


def get_top_products(limit=5):
    # Get top products by rating
    redis_client = get_redis_connection()

    products = redis_client.zrevrange(
        POPULARITY_KEY,
        0,
        limit - 1,
        withscores=True
    )

    return [
        {"product_id": product_id, "rating": rating}
        for product_id, rating in products
    ]


def get_product_position(product_id):
    # Get product position in popularity ranking
    redis_client = get_redis_connection()

    position = redis_client.zrevrank(
        POPULARITY_KEY,
        str(product_id)
    )

    return position + 1 if position is not None else None


def remove_product_from_rating(product_id):
    # Remove product from popularity ranking
    redis_client = get_redis_connection()

    redis_client.zrem(POPULARITY_KEY, str(product_id))
    print(f"Product {product_id} removed from popularity ranking.")
