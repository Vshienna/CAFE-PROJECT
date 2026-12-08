menu = {
    "expresso" : 10000,
    "latte": 25000,
    "matcha": 30000,
}

Suggestion = []
cart = []
personitem = []

def viewmenu():
    print("=====MENU=====\n", 
          "(1)Expresso\n", 
          "(2)Latte\n", 
          "(3)Mathca\n")
    print(f"\n====YOUR ORDER====\n{cart}\n")

def recipt():
    print("\n=====RECIPT====\n")
    total = 0
    for item, price, quantity in personitem:
        subtotal = price * quantity
        total += subtotal
        print(f"{item} x {quantity} = Rp{subtotal}")
        print(f"Total = Rp{total}")

while True:
    personname = input("\nWho is ordering (or finish/exit) :\n")
    if personname.lower() == "exit":
        break
    elif personname.lower() == "finish":
        recipt()
        break
    while True:
        viewmenu()
        choice=input(f"hey {personname}! what would you like to order? (or Next person)\n")
        if choice.lower() == "next":
           finalorder = f"{personname}{personitem}"
           cart.append(finalorder)
           break
        elif choice.lower() in menu:
            item = choice.lower()
            price= menu[choice.lower()]
            quantity=int(input("Enter Quantity: "))
            personitem.append([item, price, quantity])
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
        