"""
cache_manager.py
Handles saving and loading exchange rate data to/from a local JSON file.
This is the offline fallback source when the API is unreachable.
"""

import json
import os

CACHE_FILE = "rates_cache.json"


def save_rates_to_cache(rates, last_update):
    """
    Saves the given rates and timestamp to the local cache file.

    Args:
        rates (dict): currency code -> exchange rate
        last_update (str): timestamp string describing when rates were fetched
    """
    data = {
        "rates": rates,
        "last_update": last_update
    }
    try:
        with open(CACHE_FILE, "w") as f:
            json.dump(data, f, indent=2)
    except OSError as e:
        print(f"Warning: could not save rates to cache file ({e}).")


def load_rates_from_cache():
    """
    Loads rates and timestamp from the local cache file, if it exists.

    Returns:
        dict: {'rates': {...}, 'last_update': '...'} if cache exists and is valid.
        None: if the cache file doesn't exist or is corrupted.
    """
    if not os.path.exists(CACHE_FILE):
        return None

    try:
        with open(CACHE_FILE, "r") as f:
            data = json.load(f)

        if "rates" not in data or "last_update" not in data:
            print("Cache file is missing expected data.")
            return None

        return data

    except json.JSONDecodeError:
        print("Cache file is corrupted and could not be read.")
        return None
    except OSError as e:
        print(f"Warning: could not read cache file ({e}).")
        return None