from app.storage.json_store import save_user_config
import uuid


def create_user_config(data: dict):
    user = {
        "user_id": str(uuid.uuid4()),
        "role": data.get("role"),
        "locations": data.get("locations", []),
        "companies": data.get("companies", []),
        "email": data.get("email"),
        "notify_time": data.get("notify_time")
    }

    save_user_config(user)
    return user