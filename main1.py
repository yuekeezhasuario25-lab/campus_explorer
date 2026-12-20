from api_client import fetch_users
from services import filter_users, normalize_users
from storage import save_json

#temporary guide !

def display_matches(results: list[dict]) -> None:
  """Print the match count and formatted user details."""
  count = len(results)
  if count == 0:
    print("\nNo matching users found.")
    return

  label = "match" if count == 1 else "matches"
  print(f"\nFound {count} {label}:")
  for i, user in enumerate(results, start=1):
    name = user.get("name", "Unknown")
    city = user.get("city", "Unknown")
    email = user.get("email", "Unknown")
    company = user.get("company", "Unknown")
    print(f"  {i}. {name} | {city} | {email} | {company}")


def offer_export(results: list[dict]) -> None:
  """Ask the user if they want to save the current results to JSON."""
  if not results:
    return

  save_choice = (
      input("\nExport these results to JSON? (y/n): ").strip().lower()
  )
  if save_choice == "y":
    try:
      save_json(results, path="output/results.json")
      print("Saved to output/results.json")
    except OSError as exc:
      print(f"Error! Could not save file: {exc}")


def display_menu() -> None:
  try:
    raw_users = fetch_users()
  except (ValueError, RuntimeError) as exc:
    print(f"Error! Could not retrieve records: {exc}")
    return

  users = normalize_users(raw_users)

  while True:
    print("\n=== CAMPUS INFORMATION EXPLORER ===")
    print("[1] Search Users (Name and/or City)")
    print("[0] Exit")

    choice = input("Please choose a number: ").strip()
    match choice:
      case "1":
        name_query = input("Enter name (or leave blank): ")
        city_query = input("Enter city (or leave blank): ")
        results = filter_users(users, search_text=name_query, city=city_query)
        display_matches(results)
        offer_export(results)
      case "0":
        print("Thank you for using Campus Information Explorer!")
        break
      case _:
        print("Invalid choice.")


if __name__ == "__main__":
  display_menu()

#hi ty