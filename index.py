menu = {
    "expresso" : 10000,
    "latte": 25000,
    "matcha": 30000,
}

Suggestion = []
cart = []

def viewmenu():
    print("=====MENU=====\n", 
          "(1)Expresso\n", 
          "(2)Latte\n", 
          "(3)Mathca\n")
    print("\n====YOUR ORDER====\n", cart)

def recipt():
    print("\n=====RECIPT====\n")
    total = 0
    for item, price, quantity in cart:
        subtotal = price * quantity
        total += subtotal
        print(f"{item} x {quantity} = Rp{subtotal}")
        print(f"Total = Rp{total}")

while True:
    viewmenu()
    choice=input("\nEnter Item Name or Finish or Exit\n")
    if choice == "Exit":
        break
    elif choice.lower() in menu:
        item = choice.lower()
        price= menu[choice.lower()]
        quantity=int(input("Enter Quantity: "))
        cart.append([item, price, quantity])
    elif choice.lower() == "finish":
        recipt()
        break
    else:
        print("Sorry, we dont have that yet.\n")
        yesno=input("Want to add the item as suggestion?\nYes/No\n")
        if yesno.lower() == "yes":
            recomend=input("Tell us what do you want to add: ")
            Suggestion.append(recomend)
            print("we accept ur suggestion", Suggestion)
        else:
            break
        