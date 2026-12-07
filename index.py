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
    

while True:
    viewmenu()
    choice=input("\nEnter Item Name or Exit\n")
    if choice == "Exit":
        break
    elif choice.lower() in menu:
        price= menu[choice.lower()]
        quantity=input("Enter Quantity: ")
    else:
        print("Sorry, we dont have that yet.\n")
        yesno=input("Want to add the item as suggestion?\n","Yes/No")
        if yesno.lower() == "yes":
            recomend=input("Tell us what do you want to add: ")
            Suggestion.append(recomend)
        else:
            break
        
