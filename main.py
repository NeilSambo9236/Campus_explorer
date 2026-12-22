from api_client import fetch_users
from services import normalize_users, filter_users
from storage import save_json


def not_saved_message() -> None:
    print("Results not saved to JSON file.")


def get_user_input(prompt: str) -> str:
    while True:
        user_input = input(prompt).strip().lower()

        if user_input in ["y", "n"]:
            return user_input

        print("Invalid input. Please enter 'y' or 'n'. ", end="")


def run_cli(users: list[dict[str, str]]) -> list[dict[str, str]]:
    print("\nWelcome to the Campus Explorer!\n")
    
    # Get user input
    search_text = input("Enter name or keyword(press Enter to see all): ").strip()
    city = input("Enter city(press Enter to see all): ").strip()

    # gets filter users from services.py
    matches = filter_users(users, search_text, city)

    if not matches:
        print("\nNo matching users found")
        return [], None

    print(
        f"\nFound {len(matches)} {'record' if len(matches) == 1 else 'records'} related to your search criteria: "
    )

    for user in matches:
        print(
            f"ID: {user['id']:<5} | "
            f"Name: {user['name']:<25} | "
            f"Email: {user['email']:<25} | "
            f"City: {user['city']:<20} | "
            f"Company: {user['company']:<20}"
        )

    convert_to_json_choice = get_user_input(
        f"\nDo you want to save the results to a JSON file? (y/n): "
    )

    return matches, convert_to_json_choice


def main():
    # Get raw data
    raw_records = fetch_users()

    # Normalize the data
    users = normalize_users(raw_records)

    # Run the CLI, print the results, and get the user's choice whether to save the results to a JSON file or not
    records, convert_to_json_choice = run_cli(users)

    if convert_to_json_choice is None:
        not_saved_message()
        return

    if convert_to_json_choice == "y":
        path = "output/results.json"

        try:
            save_json(records, path)
            print(f"\nResults saved to {path}")

        except OSError as export_error:
            print(f"\nError saving results to {path}: {export_error}")
            not_saved_message()

    else:
        not_saved_message()


if __name__ == "__main__":
    main()
