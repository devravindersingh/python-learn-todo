#decision making - if/else/elif and dictionaries
while True:
    user_action = input("Type add, show, edit, complete or exit: ")
    user_action = user_action.strip()
    if 'add' in user_action:
        #list slicing list[leading_slice:trailing_slice]
        todo = user_action[4:] + "\n" # makes <'add do your lunch'> -> <do your lunch> - slice [add_] 4 char
        with open('todos.txt', 'r') as file:
            todos = file.readlines()
        todos.append(todo)
        with open('todos.txt', 'w') as file:
            file.writelines(todos)
    elif 'show' in user_action:
        with open('todos.txt', 'r') as file:
            todos = file.readlines()
        for index, item in enumerate(todos):
            item = item.strip("\n")
            row = f"{index + 1}-{item}"
            print(row)
    elif 'edit' in user_action:
        number = int(user_action[5:])
        number = number - 1
        with open('todos.txt', 'r') as file:
            todos = file.readlines()
        new_todo = input("Enter new todo: ") + "\n"
        todos[number] = new_todo
        with open('todos.txt', 'w') as file:
            file.writelines(todos)
    elif 'complete' in user_action:
        number = int(user_action[9:])
        with open('todos.txt', 'r') as file:
            todos = file.readlines()
        todo_completed = todos[number-1].strip("\n")
        todos.pop(number - 1)
        with open('todos.txt', 'w') as file:
            file.writelines(todos)
        print(f"Todo {todo_completed} is marked completed and removed from list")
    elif 'exit' in user_action:
        break
    else:
        print("Command is not valid")

print("Bye!")