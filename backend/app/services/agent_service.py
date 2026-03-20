from app.agent.config_manager import create_user_config


def register_user(data: dict):
    # Basic validation (minimal for now)
    required_fields = ["role", "companies", "email", "notify_time"]

    for field in required_fields:
        if field not in data or not data[field]:
            raise ValueError(f"{field} is required")

    return create_user_config(data)