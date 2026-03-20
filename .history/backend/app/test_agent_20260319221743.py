from app.agent.weekly_agent import WeeklyAgent

# Dummy user (simulate input)
test_user = {
    "user_id": "test_1",
    "roles": ["Backend Engineer", "Software Engineer"],
    "locations": ["Bangalore", "Hyderabad"],
    "country": "India",
    "experience": 2,
    "email": "www.adityaapssingh@gmail.com"
}

# Save this user temporarily
from storage.json_store import save_user_config

save_user_config(test_user)

# Run agent
WeeklyAgent().run()