from typing import Any
import requests

from config import URL


def fetch_users() -> list[dict[str, Any]]:
    attempts = 3

    for attempt in range(attempts):  # Retry up to 3 times
        try:
            response = requests.get(URL, timeout=10)
            response.raise_for_status()  # Raise an exception for HTTP errors if network issue occur
            return response.json()  # Return the JSON data if successful

        except requests.exceptions.RequestException as request_error:
            print(f"Attempt {attempt + 1} failed: {request_error}")

            if attempt == attempts - 1:  # If it's the last attempt, raise the exception
                print("Failed to retrieve data after multiple attempts.")
                # raise a RuntimeError after 3 failed attempts to fetch data from the API
                raise RuntimeError("Failed to retrieve data after multiple attempts.") from request_error 

    