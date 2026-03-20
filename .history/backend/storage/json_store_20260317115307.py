import json
import os
from typing import List, Dict

# Base data directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

USERS_FILE = os.path.join(DATA_DIR, "users.json")
JOBS_FILE = os.path.join(DATA_DIR, "jobs_seen.json")
MATCHES_FILE = os.path.join(DATA_DIR, "matches.json")


# ---------------------------
# Generic Helpers
# ---------------------------

def load_json(file_path: str):
    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_json(file_path: str, data):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)


# ---------------------------
# USER CONFIG
# ---------------------------

def save_user_config(user: Dict):
    users = load_json(USERS_FILE)

    # update if exists
    for i, u in enumerate(users):
        if u["user_id"] == user["user_id"]:
            users[i] = user
            save_json(USERS_FILE, users)
            return

    users.append(user)
    save_json(USERS_FILE, users)


def get_all_users() -> List[Dict]:
    return load_json(USERS_FILE)


# ---------------------------
# JOB DEDUPLICATION
# ---------------------------

def is_job_seen(job_id: str) -> bool:
    jobs = load_json(JOBS_FILE)
    return job_id in jobs


def add_seen_job(job_id: str):
    jobs = load_json(JOBS_FILE)

    if job_id not in jobs:
        jobs.append(job_id)
        save_json(JOBS_FILE, jobs)


# ---------------------------
# MATCH STORAGE (OPTIONAL)
# ---------------------------

def save_matches(user_id: str, matches: List[Dict]):
    all_matches = load_json(MATCHES_FILE)

    all_matches.append({
        "user_id": user_id,
        "matches": matches
    })

    save_json(MATCHES_FILE, all_matches)