"""
api_client.py
Handles communication with the free exchange rate API (open.er-api.com).
No caching, no menus here — just fetching fresh data.
"""

import urllib.request
import json

API_URL = "https://open.er-api.com/v6/latest/USD"


def fetch_latest_rates():
    """
    Fetches the latest exchange rates from the API.

    Returns:
        dict: A dictionary with 'rates' (currency -> rate) and
              'last_update' (string timestamp from the API) on success.
        None: If the fetch fails for any reason (no internet, timeout,
              bad response, etc).
    """
    try:
        with urllib.request.urlopen(API_URL, timeout=6) as response:
            raw_data = response.read()
            data = json.loads(raw_data)

        # open.er-api.com returns "result": "success" when things are fine
        if data.get("result") != "success":
            print("API responded, but did not return successful data.")
            return None

        return {
            "rates": data["rates"],
            "last_update": data.get("time_last_update_utc", "Unknown")
        }

    except urllib.error.URLError:
        print("Could not reach the exchange rate server. Check your internet connection.")
        return None
    except TimeoutError:
        print("The request to the exchange rate server timed out.")
        return None
    except json.JSONDecodeError:
        print("Received an invalid response from the server.")
        return None
    except Exception as e:
        print(f"Unexpected error while fetching rates: {e}")
        return None