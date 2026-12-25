
from database import get_redis_connection, get_postgres_connection


def add_to_cart(user_id, product_id, quantity):
    # Add product to user's cart
    redis_client = get_redis_connection()

    cart_key = f"online_store_system:cart:{user_id}"

    current_quantity = redis_client.hget(cart_key, str(product_id))

    if current_quantity:
        new_quantity = int(current_quantity) + quantity
    else:
        new_quantity = quantity

    redis_client.hset(
        cart_key,
        str(product_id),
        new_quantity
    )

    print("Product added to cart successfully!")


def update_cart_quantity(user_id, product_id, quantity):
    # Update product quantity in cart
    redis_client = get_redis_connection()

    cart_key = f"online_store_system:cart:{user_id}"

    if not redis_client.hexists(cart_key, str(product_id)):
        print("Product not found in cart.")
        return

    if quantity <= 0:
        redis_client.hdel(cart_key, str(product_id))
        print("Product removed from cart.")
    else:
        redis_client.hset(cart_key, str(product_id), quantity)
        print("Cart quantity updated successfully!")


def remove_from_cart(user_id, product_id):
    # Remove product from cart
    redis_client = get_redis_connection()

    cart_key = f"online_store_system:cart:{user_id}"

    redis_client.hdel(cart_key, str(product_id))

    print("Product removed from cart.")


def get_cart(user_id):
    # Get all products from user's cart
    redis_client = get_redis_connection()

    cart_key = f"online_store_system:cart:{user_id}"

    return redis_client.hgetall(cart_key)


def calculate_cart_total(user_id):
    # Calculate cart total using current PostgreSQL prices
    cart = get_cart(user_id)

    if not cart:
        print("Cart is empty.")
        return 0

    connection = get_postgres_connection()
    cursor = connection.cursor()

    total = 0

    try:
        for product_id, quantity in cart.items():
            cursor.execute("""
                SELECT product_name, price
                FROM products
                WHERE product_id = %s;
            """, (int(product_id),))

            product = cursor.fetchone()

            if product:
                name = product[0]
                price = float(product[1])
                subtotal = price * int(quantity)

                total += subtotal

                print(
                    f"{name}: {quantity} x {price:.2f} = {subtotal:.2f}"
                )
            else:
                print(f"Product {product_id} not found in PostgreSQL.")

        print(f"Cart total: {total:.2f}")

        return total

    finally:
        cursor.close()
        connection.close()
