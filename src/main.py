from api_client import fetch_users  
from services import normalize_users, filter_users
from storage import save_json


def run_cli(users: list[dict[str, str]]) -> list[dict[str, str]]:
    # Get user input
    search_text = input("Enter name or keyword(press Enter to see all): ").strip()
    city = input("Enter city(press Enter to see all): ").strip()

    # gets filter users from services.py
    matches = filter_users(users, search_text, city)
    print(
        f"Found {len(matches)} {'record' if len(matches) == 1 else 'records'} related to your search criteria: "
    )

    if not matches:
        print("No matching users found")
        return

    for user in matches:
        print(f"- {user['name']} ({user['city']}) | {user['email']}")


def main():
    # Get raw data
    raw_records = fetch_users()

    # Normalize the data
    users = normalize_users(raw_records)


   





if __name__ == "__main__":
    main()
