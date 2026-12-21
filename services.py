import api_client

def normalize_users(raw_records: list[dict[str]]) -> list[dict[str]]:
    users = []
    for record in raw_records:
        if not isinstance(record, dict):
            raise ValueError("Expected each user record to be an object.")

        address = record.get("address")
        city = address.get("city") if isinstance(address, dict) else None
        company = record.get("company")
        company_name = company.get("name") if isinstance(company, dict) else None

        users.append(
            {
                **record,
                "city": city or "Unknown",
                "company": company_name or "Unknown",
            }
        )

    return users


def get_users() -> list[dict[str]]:
    return normalize_users(api_client.fetch_users())


def filter_by_name(users: list[dict[str]], search_text: str) -> list[dict[str]]:
    """Returns users whose name contains search_text (case-insensitive).
    If search_text is blank, returns all users unchanged (no name filtering applied)."""
    query = search_text.strip().lower()
    if not query:
        return list(users)

    return [
        user for user in users
        if query in str(user.get("name", "")).lower()
    ]


def filter_by_city(users: list[dict[str]], city: str) -> list[dict[str]]:
    """Returns users whose city contains city (case-insensitive).
    If city is blank, returns all users unchanged (no city filtering applied)."""
    city_query = city.strip().lower()
    if not city_query:
        return list(users)

    return [
        user for user in users
        if city_query in str(user.get("city", "")).lower()
    ]


def filter_users(
    users: list[dict[str]], search_text: str = "", city: str = ""
) -> list[dict[str]]:
    """Applies name filtering and city filtering as two separate, independent
    passes. When both search_text and city are provided, a user must satisfy
    BOTH (crosscheck) to appear in the result — chaining the two filters
    achieves this without merging their logic into one combined condition."""
    by_name = filter_by_name(users, search_text)
    by_city = filter_by_city(by_name, city)
    return by_city