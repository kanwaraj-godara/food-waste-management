import json
import os

FILE_NAME = "food_data.json"


def load_food():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_food(food_list):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(food_list, file, ensure_ascii=False, indent=4)


def donate_food(food_list):
    donor = input("Your name: ")
    while True:
        phone = input("Your phone number: ")
        if len(phone) == 10 and phone.isdigit():
            break
        print("Please enter a valid 10-digit phone number.")

    food = input("Food name: ")
    while True:
        try:
            quantity = int(input("Quantity (number of people): "))
            if quantity > 0:
                break
            print("Please enter a positive number.")
        except ValueError:
            print("Please enter a valid number.")

    location = input("Pickup location: ")
    cooked = input("Khana kab bana (time): ")

    food_list.append({"donor": donor, "phone": phone, "food": food,
                      "quantity": quantity, "location": location,
                      "cooked": cooked})
    save_food(food_list)
    print("Thank you for donating food!")


def find_food(food_list):
    search = input("Enter location (Enter for all): ").strip().lower()
    found = [item for item in food_list if search in item["location"].lower()]
    if not found:
        print("No food available.")

    for number, item in enumerate(found, start=1):
        print(f"\n--- Food {number} ---")
        print("Food:", item["food"])
        print("For people:", item["quantity"])
        print("Location:", item["location"])
        print("Cooked at:", item["cooked"])
        print("Donor:", item["donor"], "-", item["phone"])


def claim_food(food_list):
    if not food_list:
        print("Abhi koi food available nahi hai.")
        return

    for number, item in enumerate(food_list, start=1):
        print(number, item["food"], "-", item["quantity"], "people -", item["location"])

    pick = input("Enter the number of the food you want to claim: ")
    if pick.isdecimal() and 1 <= int(pick) <= len(food_list):
        item = food_list.pop(int(pick) - 1)
        save_food(food_list)
        print(f"You have claimed {item['food']} from {item['donor']} - {item['phone']}")
    else:
        print("Invalid selection.")


def main():
    food_list = load_food()
    while True:
        print("\n🍲 FOOD WASTE MANAGEMENT SYSTEM")
        print("1. Donate Food")
        print("2. Find Food")
        print("3. Claim Food")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            donate_food(food_list)
        elif choice == "2":
            find_food(food_list)
        elif choice == "3":
            claim_food(food_list)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


main()
