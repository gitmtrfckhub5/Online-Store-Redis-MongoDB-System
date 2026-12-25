
from database import get_postgres_connection, get_redis_connection
import json


CACHE_TTL = 600  # 10 minutes


def get_all_products():
    # Get all products from PostgreSQL
    connection = get_postgres_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT product_id, product_name, description,
                   price, stock_quantity, is_active
            FROM products
            ORDER BY product_id;
        """)

        rows = cursor.fetchall()

        products = []

        for row in rows:
            products.append({
                "product_id": row[0],
                "product_name": row[1],
                "description": row[2],
                "price": float(row[3]),
                "stock_quantity": row[4],
                "is_active": row[5]
            })

        return products

    finally:
        cursor.close()
        connection.close()


def cache_all_products():
    # Save each product in Redis using a separate key
    redis_client = get_redis_connection()
    products = get_all_products()

    for product in products:
        key = f"product:{product['product_id']}"

        redis_client.setex(
            key,
            CACHE_TTL,
            json.dumps(product)
        )

    print(f"{len(products)} products saved to Redis cache.")


def get_product_by_id(product_id):
    # Try to get product from Redis first
    redis_client = get_redis_connection()

    key = f"product:{product_id}"
    cached_product = redis_client.get(key)

    if cached_product:
        print("Data source: Redis")
        return json.loads(cached_product)

    # If product is not in Redis, get it from PostgreSQL
    connection = get_postgres_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT product_id, product_name, description,
                   price, stock_quantity, is_active
            FROM products
            WHERE product_id = %s;
        """, (product_id,))

        row = cursor.fetchone()

        if row is None:
            print("Product not found.")
            return None

        product = {
            "product_id": row[0],
            "product_name": row[1],
            "description": row[2],
            "price": float(row[3]),
            "stock_quantity": row[4],
            "is_active": row[5]
        }

        # Save product in Redis for 10 minutes
        redis_client.setex(
            key,
            CACHE_TTL,
            json.dumps(product)
        )

        print("Data source: PostgreSQL")

        return product

    finally:
        cursor.close()
        connection.close()
