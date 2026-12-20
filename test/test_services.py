import json
from pathlib import Path
from services import filter_users, get_users, normalize_users


def load_fixture():
    """Load the offline fictional sample users."""
    fixture_path = Path(__file__).parent / "fixtures" / "users.json"
    with open(fixture_path, "r", encoding="utf-8") as file:
        return json.load(file)


def test_case_insensitive_search():
    raw_users = load_fixture()
    users = normalize_users(raw_users)

    # Search with lowercase/uppercase mix
    results = filter_users(users, search_text="kurtis", city="HOWEMOUTH")

    assert len(results) == 1
    assert results[0]["name"] == "Kurtis Weissnat"


def test_no_match_search():
    raw_users = load_fixture()
    users = normalize_users(raw_users)

    results = filter_users(users, city="Atlantis")

    assert results == []


def test_missing_address_or_city():
    # Fictional record missing 'address' completely
    raw_users = [
        {"name": "No City User", "email": "nocity@example.com"}
    ]
    users = normalize_users(raw_users)

    assert len(users) == 1
    assert users[0]["city"] == "Unknown"
    assert users[0]["company"] == "Unknown"


def test_get_users_fetches_and_normalizes(monkeypatch):
    raw_users = [
        {
            "name": "Ada Lovelace",
            "address": {"city": "London"},
            "company": {"name": "Analytical Engines"},
        }
    ]
    monkeypatch.setattr("api_client.fetch_users", lambda: raw_users)

    users = get_users()

    assert users == [
        {
            "name": "Ada Lovelace",
            "address": {"city": "London"},
            "company": "Analytical Engines",
            "city": "London",
        }
    ]