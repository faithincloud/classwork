cart =[]
while True:
    print("1. add item to cart")
    print("2. view all items in cart")
    print("3. remove item from cart")
    print("4. sum of the items")
    print("5. check out")
    choice=input("enter a number between 1 and 5 :")
    if choice == "1":
        name=input("enter item name:")
        price=int(input("enter item price: "))
        goods={"name":name, "price":price,}
        cart.append(goods)
        print("item has been added to cart.")
    elif choice == "2": 
        for item in cart:
             print(cart.index(item)+1, item["name"], item["price"])
    elif choice == "3":
        
         for item in cart:
            print(cart.index(item)+1, item["name"], item["price"])
         item_no=int(input("enter item number to be deleted"))
        
         del cart[item_no-1]
         print("one item has been deleted from cart")  
    elif choice == "4":
        
        total=0
        for item in cart:
          total+=item["price"]
        print("the sum of the item in cart", total)

    elif choice == "5":
        print("check out")
        break
    else:
        print("wrong input! \ntry again")
        
         
       
           
            