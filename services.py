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


def filter_users(
    users: list[dict[str]], search_text: str = "", city: str = ""
) -> list[dict[str]]:
    query = search_text.strip().lower()
    city_query = city.strip().lower()

    if not query and not city_query:
        return list(users)

    filtered = []
    for user in users:
        name = str(user.get("name", "")).lower()
        user_city = str(user.get("city", "")).lower()

        matches_search = not query or query in name
        matches_city = not city_query or city_query in user_city

        if matches_search and matches_city:
            filtered.append(user)

    return filtered
