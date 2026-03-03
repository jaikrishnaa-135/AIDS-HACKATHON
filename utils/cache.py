import json
import os
import hashlib
from datetime import datetime, timedelta

CACHE_DIR = os.path.join(os.getcwd(), ".cache")

def get_cache_key(data):
    """Generate a stable key for arbitrary data."""
    if isinstance(data, str):
        return hashlib.md5(data.encode()).hexdigest()
    return hashlib.md5(json.dumps(data, sort_keys=True).encode()).hexdigest()

def get_from_cache(category, key, expiry_days=7):
    """Retrieve data from cache if it exists and hasn't expired."""
    cache_path = os.path.join(CACHE_DIR, category, f"{key}.json")
    
    if not os.path.exists(cache_path):
        return None
    
    try:
        with open(cache_path, "r") as f:
            cached_data = json.load(f)
            
        timestamp = datetime.fromisoformat(cached_data["timestamp"])
        if datetime.now() - timestamp > timedelta(days=expiry_days):
            return None
            
        return cached_data["data"]
    except Exception:
        return None

def save_to_cache(category, key, data):
    """Save data to cache with a timestamp."""
    os.makedirs(os.path.join(CACHE_DIR, category), exist_ok=True)
    cache_path = os.path.join(CACHE_DIR, category, f"{key}.json")
    
    cached_data = {
        "timestamp": datetime.now().isoformat(),
        "data": data
    }
    
    try:
        with open(cache_path, "w") as f:
            json.dump(cached_data, f, indent=2)
    except Exception as e:
        print(f"Error saving to cache: {e}")
