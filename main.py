from api_client import fetch_users
from services import normalize_users, filter_users
from storage import save_json

def display_menu():
    try:
        raw_users = fetch_users()
    except (ValueError, RuntimeError) as exc:
        print(f"Error! Could not retrieve records{exc}")#change
        return

    users = normalize_users(raw_users)

while True:
    print("\n=== CAMPUS INFORMATION EXPLORER ===\n",
      "[1] Search by Name: \n",
      "[2] Search by City: \n",
      "[0] Exit\n")

    choice = input("Please choose a number: ")
    match choice:
        case "1": 
            users = input("Please enter the name you want to search: ")
            filter_users(users, search_text=search)
        case "2":
            users = input("Please enter the city you want to search: ")
            filter_users(users, city=search)
        case "0":
            print("Thank you for using Campus Information Finder!")
            break
        case _:
            print("Invalid choice.")

    if __name__ == "__main__":
        display_menu()

# search_user
# filtered_users = filter_users(normalized_users, search_text="", city="")
# save_json(filtered_users, path="output/results.json")
