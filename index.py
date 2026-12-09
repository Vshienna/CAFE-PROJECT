menu = {
    "expresso": 10000,
    "latte": 25000,
    "matcha": 30000,
    "tubruk": 5000,
}

Suggestion = []
cart = []

def viewmenu(current_person, current_items):
    print("\n===== MENU =====")
    for item, price in menu.items():
        print(f"- {item.title()} : Rp{price}")
    print(f"\n==== {current_person.upper()}'S CURRENT ORDER ====")
    if not current_items:
        print("(Empty)")
    else:
        for i, (item, price, qty) in enumerate(current_items, start=1):
            print(f"  {i}. {item.title()} x{qty} (Rp{price * qty})")
    print()

def recipt():
    print("\n===== RECEIPT =====\n")
    total = 0
    combined_items = {}

    # 1. Nested loop: print individual breakdown + combine totals
    for personname, items in cart:
        print(f"Order for {personname}:")
        for item, price, quantity in items:
            print(f"  - {item.title()} x{quantity}")
            if item in combined_items:
                existing_price, existing_qty = combined_items[item]
                combined_items[item] = (existing_price, existing_qty + quantity)
            else:
                combined_items[item] = (price, quantity)

    # 2. Print combined totals
    print("\n--- COMBINED SUMMARY ---")
    for item, (price, total_qty) in combined_items.items():
        subtotal = price * total_qty
        total += subtotal
        print(f"{item.title()} x{total_qty} = Rp{subtotal}")

    print(f"\nGrand Total = Rp{total}")

while True:
    personname = input("\nWho is ordering (or finish/exit) :\n")
    if personname.lower() == "exit":
        break
    elif personname.lower() == "finish":
        recipt()
        break

    personitem = []

    while True:
        viewmenu(personname, personitem)
        choice = input(f"Hey {personname}! Order item, or type 'remove' / 'next' / 'finish':\n").lower()
        
        if choice == "next":
            if personitem:  # Only save if they actually ordered something
                cart.append((personname, personitem))
            break
            
        elif choice == "remove":
            if not personitem:
                print("Your order is empty—nothing to remove!")
            else:
                try:
                    num = int(input("Enter the item number to remove: "))
                    if 1 <= num <= len(personitem):
                        removed = personitem.pop(num - 1)
                        print(f"Removed {removed[0].title()} x{removed[2]}!")
                    else:
                        print("Invalid item number.")
                except ValueError:
                    print("Please enter a valid number.")

        elif choice in menu:
            item = choice
            price = menu[item]
            try:
                quantity = int(input("Enter Quantity: "))
                if quantity <= 0:
                    print("Quantity must be at least 1.")
                    continue
                personitem.append((item, price, quantity))
            except ValueError:
                print("Invalid input! Please enter a number for quantity.")
            
        elif choice == "finish":
            if personitem:
                cart.append((personname, personitem))
            recipt()
            exit()
            
        else:
            print("Sorry, we don't have that yet.\n")
            yesno = input("Want to add the item as suggestion? (Yes/No)\n")
            if yesno.lower() == "yes":
                recomend = input("Tell us what do you want to add: ")
                Suggestion.append(recomend)
                print("We accept your suggestion:", Suggestion)
