from typing import Any
import requests

from config import URL


def fetch_users() -> list[dict[str, Any]]:
    attempts = 3
    
    # Retry up to 3 times
    for attempt in range(attempts): 
        try:
            response = requests.get(URL, timeout=10)
            response.raise_for_status() 
            return response.json() 

        except requests.exceptions.RequestException as request_error:
            print(f"Attempt {attempt + 1} failed: {request_error}")

            if attempt == 2:
                raise

    print("Failed to retrieve data after multiple attempts.")
