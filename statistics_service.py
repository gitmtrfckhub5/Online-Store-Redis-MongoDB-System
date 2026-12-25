
from database import get_redis_connection


# Use a separate Redis namespace for this project
VIEW_PREFIX = "online_store_system:product_views:"


def increase_product_views(product_id):
    # Increase product view counter
    redis_client = get_redis_connection()

    key = f"{VIEW_PREFIX}{product_id}"
    views = redis_client.incr(key)

    print(f"Product {product_id} views: {views}")

    return views


def get_product_views(product_id):
    # Get views for a specific product
    redis_client = get_redis_connection()

    key = f"{VIEW_PREFIX}{product_id}"
    views = redis_client.get(key)

    return int(views) if views else 0


def get_all_product_views():
    # Get views for all products
    redis_client = get_redis_connection()

    keys = redis_client.scan_iter(
        match=f"{VIEW_PREFIX}*"
    )

    statistics = []

    for key in keys:
        product_id = key.replace(VIEW_PREFIX, "")
        views = int(redis_client.get(key))

        statistics.append({
            "product_id": product_id,
            "views": views
        })

    return sorted(
        statistics,
        key=lambda item: item["views"],
        reverse=True
    )


def get_most_viewed_product():
    # Find the product with the highest number of views
    statistics = get_all_product_views()

    if not statistics:
        print("No product views recorded.")
        return None

    return statistics[0]
