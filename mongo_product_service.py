
from database import get_mongodb_connection


def get_products_collection():
    # Get products collection from MongoDB
    database = get_mongodb_connection()
    return database["products"]


def insert_demo_products():
    # Insert missing demo products without creating duplicates
    collection = get_products_collection()

    products = [
        {
            "name": "Laptop Lenovo",
            "category": "laptops",
            "price": 1050,
            "characteristics": {
                "processor": "Intel Core i5",
                "ram": "16GB",
                "storage": "512GB SSD"
            }
        },
        {
            "name": "Laptop HP",
            "category": "laptops",
            "price": 1200,
            "characteristics": {
                "processor": "Intel Core i7",
                "ram": "16GB",
                "storage": "1TB SSD"
            }
        },
        {
            "name": "Laptop ASUS",
            "category": "laptops",
            "price": 950,
            "characteristics": {
                "processor": "AMD Ryzen 5",
                "ram": "8GB",
                "storage": "512GB SSD"
            }
        },
        {
            "name": "Smartphone Samsung",
            "category": "smartphones",
            "price": 1200,
            "characteristics": {
                "screen": "6.7 inch",
                "memory": "256GB",
                "camera": "50MP"
            }
        },
        {
            "name": "Smartphone iPhone",
            "category": "smartphones",
            "price": 1400,
            "characteristics": {
                "screen": "6.1 inch",
                "memory": "128GB",
                "camera": "48MP"
            }
        },
        {
            "name": "Smartphone Xiaomi",
            "category": "smartphones",
            "price": 700,
            "characteristics": {
                "screen": "6.5 inch",
                "memory": "256GB",
                "camera": "108MP"
            }
        },
        {
            "name": "Wireless Mouse",
            "category": "peripherals",
            "price": 250,
            "characteristics": {
                "connection": "Wireless",
                "dpi": 1600,
                "buttons": 6
            }
        },
        {
            "name": "Keyboard Logitech",
            "category": "peripherals",
            "price": 150,
            "characteristics": {
                "connection": "USB",
                "layout": "QWERTY",
                "backlight": True
            }
        },
        {
            "name": "Monitor LG",
            "category": "peripherals",
            "price": 800,
            "characteristics": {
                "screen": "27 inch",
                "resolution": "1920x1080",
                "refresh_rate": "75Hz"
            }
        },
        {
            "name": "Headphones Sony",
            "category": "peripherals",
            "price": 300,
            "characteristics": {
                "connection": "Bluetooth",
                "noise_cancellation": True,
                "battery": "30 hours"
            }
        }
    ]

    existing_names = {
        product["name"]
        for product in collection.find({}, {"name": 1})
    }

    missing_products = [
        product for product in products
        if product["name"] not in existing_names
    ]

    if missing_products:
        collection.insert_many(missing_products)
        print(f"{len(missing_products)} missing products inserted.")
    else:
        print("All 10 demo products already exist.")


def get_all_mongo_products():
    # Get all products from MongoDB
    collection = get_products_collection()
    return list(collection.find())


def search_products_by_category(category):
    # Search products by category
    collection = get_products_collection()
    return list(collection.find({"category": category}))


def search_products_by_characteristic(field, value):
    # Search products by nested characteristic
    collection = get_products_collection()
    return list(collection.find({
        f"characteristics.{field}": value
    }))


def update_mongo_product_price(product_id, new_price):
    # Update product price
    from bson import ObjectId

    collection = get_products_collection()

    result = collection.update_one(
        {"_id": ObjectId(product_id)},
        {"$set": {"price": new_price}}
    )

    if result.modified_count > 0:
        print("Product price updated successfully!")
    else:
        print("Product not found or price was not changed.")


def delete_mongo_product(product_id):
    # Delete product from MongoDB
    from bson import ObjectId

    collection = get_products_collection()

    result = collection.delete_one(
        {"_id": ObjectId(product_id)}
    )

    if result.deleted_count > 0:
        print("Product deleted successfully!")
    else:
        print("Product not found.")
