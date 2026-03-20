from app.storage.json_store import *

# Test user save
save_user_config({
    "user_id": "test_1",
    "role": "Backend Engineer",
    "locations": ["India"],
    "companies": ["Google"],
    "email": "test@gmail.com",
    "notify_time": "20:00"
})

print(get_all_users())

# Test dedup
job_id = "google_sde_bangalore"

print(is_job_seen(job_id))  # False
add_seen_job(job_id)
print(is_job_seen(job_id))  # True