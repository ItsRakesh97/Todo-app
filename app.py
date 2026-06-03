# todo application 

def task(): #create the function for todo
    tasks = [] # creating empty list (storage box of tasks)
    print("\n-----WELCOME TO THE TASK MANAGEMENT APPLICATION-----")
    task_num = int(input("\n==> Enter how many tasks you want to add = ")) # entering number of task to add
    
    for i in range(1, task_num + 1):
        task_name = input(f"\n==> Enter the task {i} =")
        tasks.append(task_name)

    print(f"\n--Todays task are--\n{tasks}")

    while True:
        print("\nchoose the operation fron 1 to 5")
        operation = int(input("\nOperation are\n"
                              "1 - Add task\n"
                              "2 - Update task\n"
                              "3 - Delete task\n"
                              "4 - View task\n"
                              "5 - Exit/Stop\n" 
                              "\nchoose (1 to 5) = "))
        
        if operation == 1:
            add = input("\nenter the task you want to add = ")
            tasks.append(add)
            
            print(f"\ntask {add} has been added successfully...")
        
        elif operation == 2:
            old_task = input("Enter the task you want to update = ")
            if old_task in tasks:
                update_task = input("\nEnter the new task you want to update = ")
                ind = tasks.index(old_task)
                tasks[ind] = update_task

            print(f"\ntasks {update_task} has been update successfully... ")

        elif operation == 3:
            delete_task_name = input("\nEnter the task you want to delete = ")
            if delete_task_name in tasks:
                ind = tasks.index(delete_task_name)
                del tasks[ind]

        elif operation == 4:
            print(f"\nTotal tasks = {tasks}")

        elif operation == 5:
            print("\nclosing the program.....")
            break

        else:
            print("invalid operation! choose the correct.")
            
            
            
            
            
task()