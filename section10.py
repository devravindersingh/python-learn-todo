#fixing bug - if add is in the input regardless of the operation, its added in todo list.
while True:
    user_action = input("Type add, show, edit, complete or exit: ")
    user_action = user_action.strip()
    if user_action.startswith("add"):
        todo = user_action[4:] + "\n"
        with open('todos.txt', 'r') as file:
            todos = file.readlines()
        todos.append(todo)
        with open('todos.txt', 'w') as file:
            file.writelines(todos)
    elif user_action.startswith("show"):
        with open('todos.txt', 'r') as file:
            todos = file.readlines()
        for index, item in enumerate(todos):
            item = item.strip("\n")
            row = f"{index + 1}-{item}"
            print(row)
    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:])
            number = number - 1
            with open('todos.txt', 'r') as file:
                todos = file.readlines()
            new_todo = input("Enter new todo: ") + "\n"
            todos[number] = new_todo
            with open('todos.txt', 'w') as file:
                file.writelines(todos)
        except ValueError:
            print("Your command is not valid")
            continue
    elif user_action.startswith("complete"):
        try:
            number = int(user_action[9:])
            with open('todos.txt', 'r') as file:
                todos = file.readlines()
            todo_completed = todos[number-1].strip("\n")
            todos.pop(number - 1)
            with open('todos.txt', 'w') as file:
                file.writelines(todos)
            print(f"Todo {todo_completed} is marked completed and removed from list")
        except IndexError:
            print("There is no item with that number")
            continue
    elif user_action.startswith("exit"):
        break
    else:
        print("Command is not valid")

print("Bye!")