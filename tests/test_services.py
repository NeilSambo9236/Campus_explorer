import json
from pathlib import Path
from services import normalize_users, filter_users

#file directory path for the fixture file
FIXTURE_PATH = Path("tests/fixtures/users.json")


def load_fixture_users() -> list[dict[str, str]]:
    with open(FIXTURE_PATH, "r", encoding="utf-8") as file:
        raw_data = json.load(file)
    return normalize_users(raw_data)

#Test case 1: case insensitive search

def test_filter_case_insensitive():
    users = load_fixture_users()
    matches = filter_users(users, search_text="leanne", city="gwenborough")

    assert len(matches) == 1
    assert matches[0]["name"] == "Leanne Graham"
    assert matches[0]["city"] == "Gwenborough"

#Test case 2: no matches search

def test_no_matches_search():
    users = load_fixture_users()
    matches = filter_users(users,search_text="jimmy", city="Manila")

    assert matches == []

#Test case 3: missing city search

def test_missing_city():
   fake_user_list = [ 
     {
        "id": 53,
        "name": "Jimmy Hendrix",
        "username": "Banana",
        "email": "helloworld@banana.com",
        "city": None,
     }
   ]
   normalized_users = normalize_users(fake_user_list)
   assert normalized_users[0]["city"] == "Unknown"

    

