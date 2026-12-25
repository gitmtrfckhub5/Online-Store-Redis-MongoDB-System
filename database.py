
import os
from dotenv import load_dotenv
import psycopg2
from pymongo import MongoClient
import redis

# Load environment variables
load_dotenv()


def get_postgres_connection():
    # Connect to PostgreSQL
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        database=os.getenv("POSTGRES_DATABASE"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )


def get_mongodb_connection():
    # Connect to MongoDB
    client = MongoClient(os.getenv("MONGODB_URI"))
    return client[os.getenv("MONGODB_DATABASE")]


def get_redis_connection():
    # Connect to Redis
    client = redis.Redis(
        host=os.getenv("REDIS_HOST"),
        port=int(os.getenv("REDIS_PORT")),
        db=int(os.getenv("REDIS_DB")),
        decode_responses=True
    )
    return client


def test_connections():
    # Test PostgreSQL connection
    try:
        connection = get_postgres_connection()
        print("PostgreSQL connection successful!")
        connection.close()
    except Exception as error:
        print("PostgreSQL connection error:", error)

    # Test MongoDB connection
    try:
        database = get_mongodb_connection()
        database.command("ping")
        print("MongoDB connection successful!")
    except Exception as error:
        print("MongoDB connection error:", error)

    # Test Redis connection
    try:
        client = get_redis_connection()
        client.ping()
        print("Redis connection successful!")
    except Exception as error:
        print("Redis connection error:", error)



def create_postgres_tables():
    # Create products table if it does not exist
    connection = get_postgres_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                product_id SERIAL PRIMARY KEY,
                product_name VARCHAR(100) NOT NULL,
                description TEXT,
                price NUMERIC(10, 2) NOT NULL,
                stock_quantity INTEGER NOT NULL DEFAULT 0,
                is_active BOOLEAN DEFAULT TRUE
            );
        """)

        connection.commit()
        print("PostgreSQL products table checked successfully!")

    except Exception as error:
        connection.rollback()
        print("Table creation error:", error)

    finally:
        if cursor:
            cursor.close()
        connection.close()

def insert_demo_products():
    # Add demo products to PostgreSQL
    connection = get_postgres_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM products")
        count = cursor.fetchone()[0]

        if count == 0:
            products = [
                ("Laptop Lenovo", "Electronics", 1100.00, 10, "Lenovo laptop"),
                ("Wireless Mouse", "Accessories", 25.00, 50, "Wireless computer mouse"),
                ("Samsung Monitor", "Electronics", 300.00, 15, "Samsung monitor"),
                ("Mechanical Keyboard", "Accessories", 75.00, 20, "Gaming keyboard"),
                ("iPhone 15", "Smartphones", 900.00, 8, "Apple smartphone"),
                ("USB-C Cable", "Accessories", 12.00, 100, "USB-C charging cable"),
                ("Gaming Headset", "Electronics", 65.00, 25, "Gaming headphones"),
                ("Samsung Galaxy S24", "Smartphones", 850.00, 12, "Samsung smartphone"),
                ("Webcam Logitech", "Electronics", 55.00, 18, "Full HD webcam"),
                ("Laptop HP", "Electronics", 950.00, 7, "HP laptop")
            ]

            cursor.executemany("""
                INSERT INTO products
                (name, category, price, stock, description)
                VALUES (%s, %s, %s, %s, %s)
            """, products)

            connection.commit()
            print("Demo products added successfully!")
        else:
            print("Products already exist. Skipping demo data.")

    except Exception as error:
        connection.rollback()
        print("Insert error:", error)

    finally:
        if cursor:
            cursor.close()
        connection.close()
