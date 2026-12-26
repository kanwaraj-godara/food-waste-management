import json
import os
import time

FILE_NAME = "food_data.json"
MAX_HOURS = 4  # demo limit


def load_food():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_food(food_list):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(food_list, file, ensure_ascii=False, indent=4)


def is_fresh(item):
    # purani entries me "cooked_at" nahi hai, isliye wo fresh nahi maani jayengi
    return time.time() - item.get("cooked_at", 0) <= MAX_HOURS * 3600

def quality_check(hours):
    frige = input("Kya khana fridge me rakha gaya tha? (yes/no): ").strip().lower()
    covered = input("Kya khana dhak kar rakha gaya tha? (yes/no): ").strip().lower()
    bad = input("Kya khana kharab lag raha tha? (yes/no): ").strip().lower()

    if bad != "no" or covered != "yes":
        return False
    if frige != "yes" and hours > 2:
        return False
    return True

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

    while True:
        try:
            hours = float(input("Khana kitne ghante pehle bana tha? "))
            if hours >= 0:
                break
        except ValueError:
            pass
        print("Please enter a valid number.")

    if hours > MAX_HOURS:
        print("Sorry, ye khana donate karne ke liye purana hai.")
        return

    if not quality_check(hours):
        print("Sorry, ye khana donate karne ke liye quality se match nahi karta.")
        return

    food_list.append({"donor": donor, "phone": phone, "food": food,
                      "quantity": quantity, "location": location,
                      "cooked_at": time.time() - hours * 3600})
    save_food(food_list)
    print("Thank you for donating food!")


def find_food(food_list):
    search = input("Enter location (Enter for all): ").strip().lower()
    found = [item for item in food_list
             if is_fresh(item) and search in item["location"].lower()]
    if not found:
        print("No food available.")

    for number, item in enumerate(found, start=1):
        print(f"\n--- Food {number} ---")
        print("Food:", item["food"])
        print("For people:", item["quantity"])
        print("Location:", item["location"])
        print("Cooked:", round((time.time() - item["cooked_at"]) / 3600, 1), "hours ago")
        print("Donor:", item["donor"], "-", item["phone"])


def claim_food(food_list):
    available = [item for item in food_list if is_fresh(item)]
    if not available:
        print("Abhi koi food available nahi hai.")
        return

    for number, item in enumerate(available, start=1):
        print(number, item["food"], "-", item["quantity"], "people -", item["location"])

    pick = input("Enter the number of the food you want to claim: ")
    if pick.isdecimal() and 1 <= int(pick) <= len(available):
        item = available[int(pick) - 1]
        if not is_fresh(item):
            print("Sorry, ye khana ab purana ho gaya hai.")
            return
        food_list.remove(item)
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
