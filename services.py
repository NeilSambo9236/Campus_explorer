from storage import save_json


def normalize_users(raw_records: list[dict]) -> list[dict[str, str]]:
    normalized_records = []

    for record in raw_records:
        address = record.get("address")
        company = record.get("company")

        if address is None or address == {}:
            address = {"city": "Unknown"}  # Provide a default value for missing address
           

        if company is None or company == {}:
            company = {"name": "Unknown"}  # Provide a default value for missing company
            

        # Handles missing values and None values by providing default values
        normalized_record = {
            "id": record.get("id") if record.get("id") is not None else "Unknown",
            "name": record.get("name") if record.get("name") is not None else "Unknown",
            "email": record.get("email")
            if record.get("email") is not None
            else "Unknown",
            "city": address.get("city")
            if address.get("city") is not None
            else "Unknown",
            "company": company.get("name")
            if company.get("name") is not None
            else "Unknown",
        }

        normalized_records.append(normalized_record)

    return normalized_records


def search_users(user: dict[str, str], search_text: str) -> bool:
    # Searches all the user's fields using the search_text
    # Returns True if found, and False if not found
    return (
        True
        if (
            search_text.lower() in str(user["id"])
            or search_text.lower() in user["name"].lower()
            or search_text.lower() in user["email"].lower()
            or search_text.lower() in user["company"].lower()
        )
        else False
    )


def filter_users(
    users: list[dict[str, str]], search_text: str, city: str
) -> list[dict[str, str]]:
    filtered_records = []

    # If both search_text and city are provided, filter by both
    if city and search_text:
        # Gets all the users in the city provided
        user_in_the_same_city = [
            user for user in users if user["city"].lower() == city.lower()
        ]

        # Filters the search by those who are in the city provided
        for user in user_in_the_same_city:
            if search_users(user, search_text):
                filtered_records.append(user)

    # If only search_text is provided, filter by search_text
    elif not city and search_text:
        for user in users:
            if search_users(user, search_text):
                filtered_records.append(user)

    # If only city is provided, filter by city
    elif city and not search_text:
        for user in users:
            if user["city"].lower() == city.lower():
                filtered_records.append(user)

    # If both is empty, return all users
    else:
        filtered_records = users

    return filtered_records


# def save_json(records, path):
#     choice = input("\nSave results to JSON? (y/n): ").strip().lower()
#     if choice == "y":
#         path = ( input("Output path [output/results.json]: ").strip()
#         or "output/results.json"
#         )
#         try:
#             save_json(matches, path)
#             print(f"Saved sucessfully to {path}")
#         except Exception as err:
#             print(f"Error saving to {path}: {err}")
