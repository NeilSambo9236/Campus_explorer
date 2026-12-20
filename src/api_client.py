from typing import Any
import requests

from config import URL


def fetch_users() -> list[dict[str, Any]]:
    attempts = 3

    for attempt in range(attempts):  # Retry up to 3 times
        try:
            response = requests.get(URL, timeout=10)
            response.raise_for_status()  # Raise an exception for HTTP errors
            return response.json()  # Return the JSON data if successful

        except requests.exceptions.RequestException as request_error:
            print(f"Attempt {attempt + 1} failed: {request_error}")

            if attempt == 2:  # If it's the last attempt, raise the exception
                raise

    print("Failed to retrieve data after multiple attempts.")
