from api_client import fetch_users
from services import normalize_users, filter_users
from storage import save_json


def print_table(results: list[dict]) -> None:
    headers = ["#", "Name", "City", "Email", "Company"]
    rows = []
    for i, user in enumerate(results, start=1):
        rows.append([
            str(i),
            str(user.get("name", "Unknown")),
            str(user.get("city", "Unknown")),
            str(user.get("email", "Unknown")),
            str(user.get("company", "Unknown")),
        ])

    widths = [
        max(len(headers[idx]), *(len(row[idx]) for row in rows)) if rows else len(headers[idx])
        for idx in range(len(headers))
    ]

    def format_row(row: list[str]) -> str:
        return " | ".join(cell.ljust(widths[idx]) for idx, cell in enumerate(row))

    separator = "-+-".join("-" * w for w in widths)
    print(format_row(headers))
    print(separator)
    for row in rows:
        print(format_row(row))


def display_matches(results: list[dict]) -> None:
    count = len(results)
    print(f"\nTotal match case: {count}")
    if count == 0:
        print("No matching users found.")
        return
    print_table(results)


def offer_export(results: list[dict]) -> None:
    if not results:
        return
    save_choice = (
        input("\nDo you want to export these results to JSON? (y/n): ").strip().lower()
    )
    if save_choice == "y":
        try:
            save_json(results, path="output/results.json")
            print("Thank you! Saved to output/results.json")
        except OSError as exc:
            print(f"Error! Could not save file: {exc}")


def get_search_inputs(max_attempts: int = 3) -> tuple[str, str] | None:
    """Prompts for name/city. Either may be blank, but not both.
    Retries up to max_attempts times if both are left blank; returns
    None (signal to exit) if still blank after the last attempt."""
    for attempt in range(1, max_attempts + 1):
        name_query = input("Please enter name (or leave blank): ").strip()
        city_query = input("Please enter city (or leave blank): ").strip()

        if name_query or city_query:
            return name_query, city_query

        remaining = max_attempts - attempt
        if remaining > 0:
            print(f"\nBoth fields were blank! Please try again. [{remaining} attempt(s) left]")

    print("\nNo search were made after 3 attempts. Exiting program.")
    return None


def display_menu() -> None:
    try:
        raw_users = fetch_users()
    except (ValueError, RuntimeError) as exc:
        print(f"Error! Could not retrieve records: {exc}")
        return

    users = normalize_users(raw_users)

    while True:
        print("\n=== CAMPUS INFORMATION EXPLORER ===")

        search_inputs = get_search_inputs()
        if search_inputs is None:
            break

        name_query, city_query = search_inputs
        results = filter_users(users, search_text=name_query, city=city_query)

        display_matches(results)
        offer_export(results)

        again = input("\nSearch again? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for using Campus Information Explorer!")
            break


if __name__ == "__main__":
    display_menu()