todo_list=[]
#Function to add a task
def add_task():
    task=input("Enter a task:")
    todo_list.append({"Task": task, "status": "pending"})
    print("New Task Added Successfully!\n")

#Function to view task
def view_task():
    print("Your Todo list:")
    if len(todo_list)==0:
        print("No pending tasks!")
    else:
        for index,task in enumerate(todo_list,1):
            print(f"{index}. Task   : {task['Task']}")
            print(f"   Status : {task['status']}")
            print("-" * 30)
           

#Function to remove task
def remove_task():
    if len(todo_list)==0:
        print("list is Empty!")
    else:
        try:
            search_index=int(input("Enter the task number that you want to remove:"))-1
            if 0<=search_index<len(todo_list):
                removed_task=todo_list.pop(search_index)
                print("\n Task Removed Successfully!")
                print(f"Task   : {removed_task['Task']}")
                print(f"Status : {removed_task['status']}")
                print("-" * 30)
            else:
                print("Invalid Task Number.")
        except ValueError:
            print("Please Enter a Valid Task Number")


#Funtion to mark a task completed
def mark_done():
    if len(todo_list)==0:
        print("list is Empty!")
    else:
        try:
            search_index=int(input("Enter the task number that you want to mark as complete:"))-1
            if 0<=search_index<len(todo_list):
                todo_list[search_index]['status'] = "done"

                print("\n Task is done Successfully!")
                print(f"Task   : {todo_list[search_index]['Task']}")
                print(f"Status : {todo_list[search_index]['status']}")
                print("-" * 30)
            else:
                print("Invalid Task Number.")
        except ValueError:
            print("Please Enter a Valid Task Number")


#Function to search a task
def search_task():
    if len(todo_list) == 0:
        print("List is Empty!")
        return
    search_name = input("Enter task to search: ").strip().lower()
    found = False
    for task in todo_list:
        if task["Task"].lower() == search_name:
            print("\n Task Found!")
            print(f"Task   : {task['Task']}")
            print(f"Status : {task['status']}")
            print("-" * 30)
            found = True
            break
    if not found:
        print(" Task not found!")


#Function to edit a task
def edit_task():
    if len(todo_list) == 0:
        print("List is Empty!")
        return
    view_task()
    try:
        search_index = int(input("Enter task number to edit: ")) - 1
        if 0 <= search_index < len(todo_list):
            old_task = todo_list[search_index]["Task"]
            new_task = input("Enter new task: ")
            todo_list[search_index]["Task"] = new_task
            print("\nTask Updated Successfully!")
            print(f"Old Task : {old_task}")
            print(f"New Task : {new_task}")
            print("-" * 30)
        else:
            print("Invalid Task Number.")
    except ValueError:
        print("Please Enter a Valid Number.")                    
    

def edit_task():
    if len(todo_list) == 0:
        print("List is Empty!")
    else:
        view_task()
        try:
            search_index = int(input("Enter the task number you want to edit: ")) - 1
            if 0 <= search_index < len(todo_list):
                old_task = todo_list[search_index]["Task"]
                new_task = input("Enter the new task: ")
                todo_list[search_index]["Task"] = new_task
                print("\n✅ Task Updated Successfully!")
                print(f"Old Task : {old_task}")
                print(f"New Task : {new_task}")
                print("-" * 30)
            else:
                print("Invalid Task Number.")
        except ValueError:
            print("Please Enter a Valid Task Number.")
                     
        
def menu():
    while(True):
        print("----- Main Mean----")
        print("1.Add a New Task")
        print("2.View All Tasks")
        print("3.Remove a Task")
        print("4.Mark a Task as completed")
        print("5.search a Task")
        print("6.Edit Task")
        print("7.Exit")

        choice=input("Enter your choice:")
        if choice=="1":
            add_task()
        elif choice=="2":
            view_task()
        elif choice=="3":
            remove_task()
        elif choice=="4":
            mark_done()
        elif choice=="5":
            search_task()
        elif choice=="6":
            edit_task()
        elif choice=="7":
            print("Exiting the application....")
            exit()
        else:
            print("Invalid choice! please Try again!!!")        

menu()            
        