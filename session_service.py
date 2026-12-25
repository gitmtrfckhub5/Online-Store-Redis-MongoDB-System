
import uuid
from datetime import datetime
from database import get_redis_connection


SESSION_TTL = 1800
SESSION_PREFIX = "online_store_system:session:"


def create_session(user_id):
    # Create a unique session ID
    redis_client = get_redis_connection()

    session_id = str(uuid.uuid4())
    session_key = f"{SESSION_PREFIX}{session_id}"

    session_data = {
        "user_id": str(user_id),
        "created_at": datetime.now().isoformat()
    }

    redis_client.hset(session_key, mapping=session_data)
    redis_client.expire(session_key, SESSION_TTL)

    print("Session created successfully!")
    print(f"Session ID: {session_id}")

    return session_id


def check_session(session_id):
    # Check if the session exists
    redis_client = get_redis_connection()
    session_key = f"{SESSION_PREFIX}{session_id}"

    if redis_client.exists(session_key):
        print("Session is active.")
        return redis_client.hgetall(session_key)

    print("Session does not exist or has expired.")
    return None


def delete_session(session_id):
    # Delete the session
    redis_client = get_redis_connection()
    session_key = f"{SESSION_PREFIX}{session_id}"

    redis_client.delete(session_key)
    print("Session ended successfully.")
