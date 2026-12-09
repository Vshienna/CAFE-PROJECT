menu = {
    "expresso": 10000,
    "latte": 25000,
    "matcha": 30000,
}

Suggestion = []
cart = []

def viewmenu():
    print("\n=====MENU=====\n", 
          "(1) Expresso - Rp10000\n", 
          "(2) Latte    - Rp25000\n", 
          "(3) Matcha   - Rp30000\n")
    print(f"====YOUR ORDER====\n{cart}\n")

def recipt():
    print("\n=====RECIPT====\n")
    total = 0
    combined_items = {}  # Dictionary to combine same drinks across different people

    # 1. Nested loop to collect and sum up all items
    for personname, items in cart:
        for item, price, quantity in items:
            if item in combined_items:
                # Item already exists: add the new quantity to the existing one
                existing_price, existing_qty = combined_items[item]
                combined_items[item] = (existing_price, existing_qty + quantity)
            else:
                # First time seeing this item: store (price, quantity)
                combined_items[item] = (price, quantity)

    # 2. Loop through the combined dictionary to print the final receipt
    for item, (price, total_qty) in combined_items.items():
        subtotal = price * total_qty
        total += subtotal
        print(f"{item} x{total_qty} = Rp{subtotal}")

    print(f"\nTotal = Rp{total}")


while True:
    personname = input("\nWho is ordering (or finish/exit) :\n")
    if personname.lower() == "exit":
        break
    elif personname.lower() == "finish":
        recipt()
        break

    # Reset personitem inside the outer loop so each person starts with an empty list
    personitem = []

    while True:
        viewmenu()
        choice = input(f"hey {personname}! what would you like to order? (or Next / Finish)\n")
        
        if choice.lower() == "next":
            finalorder = (personname, personitem)
            cart.append(finalorder)
            break
            
        elif choice.lower() in menu:
            item = choice.lower()
            price = menu[item]
            quantity = int(input("Enter Quantity: "))
            personitem.append((item, price, quantity))
            
        elif choice.lower() == "finish":
            # Save the current person's order before printing the receipt
            if personitem:
                cart.append((personname, personitem))
            recipt()
            exit()
            
        else:
            print("Sorry, we dont have that yet.\n")
            yesno = input("Want to add the item as suggestion?\nYes/No\n")
            if yesno.lower() == "yes":
                recomend = input("Tell us what do you want to add: ")
                Suggestion.append(recomend)
                print("we accept ur suggestion", Suggestion)
            else:
                break
