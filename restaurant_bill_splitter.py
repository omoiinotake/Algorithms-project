# Restaurant Bill Splitter
# Beginner final project - "Thinking in Algorithms and in Complexity"
# Make an order from the menu, then split the bill between people.
# Only standard Python is used.


# Menu: dish name -> price in tenge (KZT)
menu = {
    "Plov": 2500,
    "Lagman": 2400,
    "Manty": 2200,
    "Shashlik": 3200,
    "Salad": 2100,
    "Tea": 800,
    "Coffee": 1100,
}

# Order: dish name -> how many. It is empty at the start.
order = {}

# Service charge in percent
SERVICE = 10


def get_number(message, smallest, biggest):
    # Ask again and again until the user types a correct number
    while True:
        text = input(message)
        if not text.isdigit():
            print("Please type digits only.")
        elif int(text) < smallest or int(text) > biggest:
            print(f"Please type a number from {smallest} to {biggest}.")
        else:
            return int(text)


def show_menu():
    # Print every dish with its number and price
    print("\n------ MENU ------")
    number = 1
    for name in menu:
        print(f"{number}. {name} - {menu[name]} KZT")
        number = number + 1


def search_dish():
    # Linear search: check every dish name one by one
    word = input("Type a dish name: ").lower()
    if word == "":
        print("You did not type anything.")
        return
    found = False
    for name in menu:
        if word in name.lower():
            print(f"Found: {name} - {menu[name]} KZT")
            found = True
    if not found:
        print("Nothing found.")


def add_dish():
    # Choose a dish by its number and add it to the order
    show_menu()
    names = list(menu)
    choice = get_number("Dish number: ", 1, len(names))
    amount = get_number("How many (1-20): ", 1, 20)
    name = names[choice - 1]
    if name in order:
        order[name] = order[name] + amount
    else:
        order[name] = amount
    print(f"Added: {amount} x {name}")


def choose_from_order():
    # Show the order with numbers and return the chosen dish name
    names = list(order)
    number = 1
    for name in names:
        print(f"{number}. {name} x {order[name]}")
        number = number + 1
    choice = get_number("Choose a number: ", 1, len(names))
    return names[choice - 1]


def change_amount():
    # Edit how many of one dish are in the order
    if len(order) == 0:
        print("Your order is empty.")
        return
    name = choose_from_order()
    order[name] = get_number("New amount (1-20): ", 1, 20)
    print(f"{name} now: {order[name]}")


def remove_dish():
    # Delete one dish from the order
    if len(order) == 0:
        print("Your order is empty.")
        return
    name = choose_from_order()
    del order[name]
    print(f"{name} removed.")


def get_subtotal():
    # Add up price * amount for every dish in the order
    subtotal = 0
    for name in order:
        subtotal = subtotal + menu[name] * order[name]
    return subtotal


def show_order():
    # Print the order and the subtotal
    if len(order) == 0:
        print("Your order is empty.")
        return
    print("\n------ YOUR ORDER ------")
    for name in order:
        print(f"{name} x {order[name]} = {menu[name] * order[name]} KZT")
    print(f"Subtotal: {get_subtotal()} KZT")


def split_bill():
    # Add service and tip, then split the total between people
    if len(order) == 0:
        print("Your order is empty. Add a dish first.")
        return
    show_order()
    tip = get_number("Tip in percent (0-30): ", 0, 30)
    people = get_number("How many people (1-20): ", 1, 20)

    subtotal = get_subtotal()
    service_money = subtotal * SERVICE // 100
    tip_money = subtotal * tip // 100
    total = subtotal + service_money + tip_money
    each = round(total / people)

    print(f"Service ({SERVICE}%): {service_money} KZT")
    print(f"Tip ({tip}%): {tip_money} KZT")
    print(f"TOTAL: {total} KZT")
    print(f"Each of {people} people pays: {each} KZT")
    order.clear()
    print("Thank you! The order is now empty.")


def main():
    # Show the main menu until the user chooses 0
    print("Welcome to the Restaurant Bill Splitter!")
    while True:
        print("\n1. Show menu")
        print("2. Search dish")
        print("3. Add dish")
        print("4. Change amount")
        print("5. Remove dish")
        print("6. Show my order")
        print("7. Split the bill")
        print("0. Exit")
        choice = get_number("Your choice: ", 0, 7)

        if choice == 1:
            show_menu()
        elif choice == 2:
            search_dish()
        elif choice == 3:
            add_dish()
        elif choice == 4:
            change_amount()
        elif choice == 5:
            remove_dish()
        elif choice == 6:
            show_order()
        elif choice == 7:
            split_bill()
        else:
            print("Goodbye!")
            break


main()
