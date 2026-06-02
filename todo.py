# create todo app
task=[]
while True:
    print("1. create a new task")
    print("2. view all task")
    print("3. delete a task")
    print("4. edit task")
    print("5. exit app")
    choice=input("enter a number between 1 and 5 :")
    if choice == "1":
        name=input("enter task name:")
        due_date=input("enter due date(dd-mm-yy):")
        status="pending"
        new_task={"name":name, "due_date":due_date, "status":status}
        task.append(new_task)
        print("new task has been added to the task list.")
    elif choice == "2":
        for item in task:
            print(task.index(item)+1, item["name"], item["due_date"], item["status"])
    elif choice == "3":
         #loop through the task list and display each item
         for item in task:
            print(task.index(item)+1, item["name"], item["due_date"], item["status"])
         item_no=int(input("enter item number to be deleted"))
         # delete i tem from the task list
         del task[item_no-1]
         print("one item has been deleted from task list")
    elif choice == "4":
       for item in task:
            print(task.index(item)+1, item["name"], item["due_date"], item["status"])
       item_no=int(input("enter item number to marked completed")) 
       task[item_no-1]["status"]="completed"
       print("one item has been marked completed.")
    elif choice == "5":
        print("you are logged out!")
        break
    else:
        print("wrong input! \ntry again")
