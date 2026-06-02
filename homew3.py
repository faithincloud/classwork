task=[]
cart=[]

item1 = "book"
price1 = 200

item2 = "pen"
price2 = 50

item3 = "school bag"
price3 = 3000

item4 = "water bottle "
price4 = "1000"
while True:
    print("1. add item to cart")
    print("2. view all items in cart")
    print("3. remove item from cart")
    choice=input("enter a number between 1 and 3 :")
    if choice =="1": 

     print(" available items:")
     print(item1 , price1)
     print(item2 , price2)
     print( item3 , price3)
     print(item4 , price4)

     item_choice = input ("choose item: ")
     if item_choice == "1": cart.append("book")
     elif item_choice == "2": cart.append("pen")
     elif item_choice == "3": cart.append("schooolbag")
     elif item_choice == "4": cart.append("waterbottle")
     print("item added !")

    elif choice=="2":
       print(cart)