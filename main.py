from recommendation_service import (
    insert_demo_recommendations,
    get_user_recommendations,
    update_user_recommendations
)


from order_service import (
    insert_demo_orders,
    create_order,
    get_orders_by_customer,
    get_orders_by_status,
    update_order_status,
    calculate_order_total
)


from activity_service import (
    insert_demo_activity,
    add_activity,
    get_user_activity,
    get_activity_by_type,
    get_activity_by_date,
    count_activity_by_type
)


from review_service import (
    insert_demo_reviews,
    add_review,
    get_product_reviews,
    get_high_rated_reviews,
    update_review,
    delete_review,
    get_average_product_rating
)


from mongo_product_service import (
    insert_demo_products,
    get_all_mongo_products,
    search_products_by_category,
    search_products_by_characteristic,
    update_mongo_product_price,
    delete_mongo_product
)


from popularity_service import (
    add_product_rating,
    get_top_products,
    get_product_position,
    remove_product_from_rating
)


from session_service import (
    create_session,
    check_session,
    delete_session
)


from statistics_service import (
    increase_product_views,
    get_product_views,
    get_all_product_views,
    get_most_viewed_product
)

from cart_service import (
    add_to_cart,
    update_cart_quantity,
    remove_from_cart,
    get_cart,
    calculate_cart_total
)

from database import (
    test_connections,
    create_postgres_tables,
    get_mongodb_connection
)

from product_cache_service import (
    get_all_products,
    cache_all_products,
    get_product_by_id
)


def main():
    print("========== ONLINE STORE SYSTEM ==========\n")

    # Test database connections
    test_connections()

    print("\n========== POSTGRESQL SETUP ==========")

    # Check products table
    create_postgres_tables()

    print("\n========== PRODUCT CATALOG ==========")

    # Get products from PostgreSQL
    products = get_all_products()

    for product in products:
        print(product)

    print("\n========== REDIS CACHE ==========")

    # Save all products in Redis
    cache_all_products()

    print("\n========== PRODUCT SEARCH ==========")

    # First request: Redis cache miss
    print("\nFirst request:")
    product = get_product_by_id(1)
    print(product)

    # Second request: Redis cache hit
    print("\nSecond request:")
    product = get_product_by_id(1)
    print(product)


    print("\n========== PRODUCT VIEW STATISTICS ==========")

    # Simulate product views
    increase_product_views(1)
    increase_product_views(1)
    increase_product_views(2)
    increase_product_views(3)
    increase_product_views(1)
    increase_product_views(2)

    # Get views for one product
    print("\nViews for product 1:")
    print(get_product_views(1))

    # Display all product views
    print("\nAll product views:")

    for item in get_all_product_views():
        print(item)

    # Find the most viewed product
    print("\nMost viewed product:")
    print(get_most_viewed_product())


    print("\n========== SHOPPING CART ==========")

    # Add products to user cart
    user_id = 1

    add_to_cart(user_id, 1, 2)
    add_to_cart(user_id, 2, 3)
    add_to_cart(user_id, 3, 1)

    # Display cart
    print("\nUser cart:")
    cart = get_cart(user_id)

    for product_id, quantity in cart.items():
        print(f"Product ID: {product_id}, Quantity: {quantity}")

    # Update product quantity
    print("\nUpdating cart:")
    update_cart_quantity(user_id, 2, 5)

    # Calculate cart total
    print("\nCart details:")
    calculate_cart_total(user_id)

    # Remove product from cart
    print("\nRemoving product:")
    remove_from_cart(user_id, 3)

    # Display updated cart
    print("\nUpdated cart:")
    print(get_cart(user_id))

    print("\nUpdated cart total:")
    calculate_cart_total(user_id)

    print("\n========== USER SESSIONS ==========")

    # Create a session for user
    session_id = create_session(1)

    # Check session
    print("\nChecking session:")
    session = check_session(session_id)
    print(session)

    # Delete session
    print("\nDeleting session:")
    delete_session(session_id)

    # Check deleted session
    print("\nChecking deleted session:")
    check_session(session_id)

    print("\n========== PRODUCT POPULARITY RATING ==========")

    # Add product ratings
    add_product_rating(1, 4.8)
    add_product_rating(2, 4.5)
    add_product_rating(3, 4.9)
    add_product_rating(4, 4.2)
    add_product_rating(5, 4.7)
    add_product_rating(6, 4.0)

    # Display top 5 products
    print("\nTop 5 popular products:")
    for product in get_top_products():
        print(product)

    # Display product position
    print("\nPosition of product 1:")
    print(get_product_position(1))

    # Update product rating
    print("\nUpdating product rating:")
    add_product_rating(2, 4.95)

    print("\nUpdated top 5:")
    for product in get_top_products():
        print(product)

    # Remove product from rating
    print("\nRemoving product 6:")
    remove_product_from_rating(6)

    print("\nFinal top 5:")
    for product in get_top_products():
        print(product)

    print("\n========== MONGODB PRODUCT CATALOG ==========")

    # Insert demo products
    insert_demo_products()

    # Display all products
    print("\nAll MongoDB products:")
    products = get_all_mongo_products()

    for product in products:
        print(product)

    # Search products by category
    print("\nLaptops:")
    laptops = search_products_by_category("laptops")

    for product in laptops:
        print(product)

    # Search products by characteristic
    print("\nProducts with 16GB RAM:")
    products = search_products_by_characteristic("ram", "16GB")

    for product in products:
        print(product)

    # Update product price
    print("\nUpdating product price:")
    product_id = products[0]["_id"]
    update_mongo_product_price(str(product_id), 1100)

    # Delete a product
    print("\nDeleting a product:")
    all_products = get_all_mongo_products()
    product_to_delete = all_products[-1]
    delete_mongo_product(str(product_to_delete["_id"]))

    # Display products after changes
    print("\nProducts after update and deletion:")
    for product in get_all_mongo_products():
        print(product)

    print("\n========== MONGODB PRODUCT REVIEWS ==========")

    # Insert demo reviews
    insert_demo_reviews()

    # Get products for review tests
    mongo_database = get_mongodb_connection()
    products_collection = mongo_database["products"]
    first_product = products_collection.find_one({"name": "Laptop Lenovo"})
    product_id = str(first_product["_id"])

    # Display reviews for a product
    print("\nReviews for Laptop Lenovo:")
    reviews = get_product_reviews(product_id)

    for review in reviews:
        print(review)

    # Display reviews with rating 4 or higher
    print("\nReviews with rating 4 or higher:")
    high_rated = get_high_rated_reviews()

    for review in high_rated:
        print(review)

    # Calculate average rating
    print("\nAverage rating for Laptop Lenovo:")
    print(get_average_product_rating(product_id))

    # Update a review
    print("\nUpdating first review:")
    if reviews:
        review_id = str(reviews[0]["_id"])
        update_review(review_id, "Updated review: Excellent laptop!")

    # Add a new review
    print("\nAdding a new review:")
    add_review(product_id, "user10", 5, "Excellent product!")

    # Display updated reviews
    print("\nUpdated reviews:")
    for review in get_product_reviews(product_id):
        print(review)

    # Delete the added review
    print("\nDeleting the new review:")
    all_reviews = get_product_reviews(product_id)
    new_review = all_reviews[-1]
    delete_review(str(new_review["_id"]))

    print("\nFinal average rating:")
    print(get_average_product_rating(product_id))

    print("\n========== MONGODB USER ACTIVITY ==========")

    # Insert demo activity
    insert_demo_activity()

    # Display activity history for user1
    print("\nActivity history for user1:")
    user_activity = get_user_activity("user1")
    for activity in user_activity:
        print(activity)

    # Search activity by event type
    print("\nAll product view events:")
    view_events = get_activity_by_type("view_product")
    for activity in view_events:
        print(activity)

    # Filter activity by date
    from datetime import datetime, timedelta

    end_date = datetime.now()
    start_date = end_date - timedelta(days=1)

    print("\nActivity from the last 24 hours:")
    recent_activity = get_activity_by_date(start_date, end_date)
    print(f"Found {len(recent_activity)} activity records.")

    # Add a new activity
    print("\nAdding new activity:")
    add_activity(
        "user1",
        "search",
        {"query": "gaming laptop"}
    )

    # Count events by type
    print("\nActivity count by event type:")
    for item in count_activity_by_type():
        print(item)


    print("\n========== MONGODB ORDERS ==========")

    # Insert demo orders
    insert_demo_orders()

    # Find orders by customer
    print("\nOrders for user1:")
    user_orders = get_orders_by_customer("user1")

    for order in user_orders:
        print(order)

    # Find orders by status
    print("\nCompleted orders:")
    completed_orders = get_orders_by_status("completed")

    for order in completed_orders:
        print(order)

    # Calculate order total
    if user_orders:
        first_order_id = str(user_orders[0]["_id"])

        print("\nFirst order total:")
        print(calculate_order_total(first_order_id))

        # Update order status
        print("\nUpdating order status:")
        update_order_status(first_order_id, "completed")

    # Create a new order
    print("\nCreating a new order:")

    new_order_id = create_order(
        {
            "customer_id": "user3",
            "name": "Maksym Shevchenko",
            "email": "maksym@example.com"
        },
        [
            {
                "product_name": "Laptop HP",
                "quantity": 1,
                "price": 1200
            },
            {
                "product_name": "Wireless Mouse",
                "quantity": 1,
                "price": 250
            }
        ],
        {
            "city": "Odesa",
            "address": "Central Street 15",
            "delivery_method": "Courier"
        }
    )

    print("\nNew order total:")
    print(calculate_order_total(new_order_id))

    print("\n========== MONGODB + REDIS RECOMMENDATIONS ==========")

    # Insert demo recommendations
    insert_demo_recommendations()

    # First request: get recommendations from MongoDB
    print("\nFirst request for user1:")
    recommendations = get_user_recommendations("user1")
    print(recommendations)

    # Second request: get recommendations from Redis
    print("\nSecond request for user1:")
    recommendations = get_user_recommendations("user1")
    print(recommendations)

    # Update recommendations
    print("\nUpdating recommendations:")

    new_recommendations = [
        {
            "product_id": "new_product_1",
            "name": "Gaming Laptop",
            "price": 1800
        },
        {
            "product_id": "new_product_2",
            "name": "Gaming Mouse",
            "price": 350
        }
    ]

    update_user_recommendations("user1", new_recommendations)

    # Request recommendations after update
    print("\nRequest after update:")
    updated_recommendations = get_user_recommendations("user1")
    print(updated_recommendations)

if __name__ == "__main__":
    main()
