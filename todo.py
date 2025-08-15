todo_list = []

while True:
    user_input = input("Welcome, how do you want to continue: ")
    user_input = user_input.lower()

        
    if ("add task" in user_input):
            new_task = input("Enter a task: ")
            todo_list.append(new_task)
            print("Updated task list:", todo_list)
            
    elif ("remove task" in user_input):
            print("Current list:", todo_list)
            del_task = input("Which task to remove?: ")
            del_task = del_task.lower()
            todo_list.remove(del_task)
            print("Updated list:", todo_list)
            
    elif("show" in user_input):
            print(todo_list)
            
    elif("close" in user_input):
        break
        
    else:
        print("Enter valid input")
    
    