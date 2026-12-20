import requests


def fetch_users() -> list[dict]:
    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/users", timeout=10
        )
        response.raise_for_status()
        records = response.json()
    except ValueError as exc:
        raise ValueError("Invalid JSON received from the API.") from exc #change
    except requests.RequestException as exc:
        raise RuntimeError(
            "Service unavailable. Could not retrieve user records." #change
        ) from exc

    if not isinstance(records, list) or not all(
        isinstance(record, dict) for record in records
    ):
        raise ValueError("Expected a list of user records from the API.") #friendly message baguhin to jeega

    return records