#custom funtions with arguments and Defaults
def get_todos(filepath):
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local

def write_todos(filepath, todos_arg):
    with open(filepath, "w") as file:
        file.writelines(todos_arg)


while True:
    user_action = input("Type add, show, edit, complete or exit: ")
    user_action = user_action.strip()
    if user_action.startswith("add"):
        todo = user_action[4:] + "\n"
        todos = get_todos("todos.txt") # we can alse use (filepath="todos.txt") -but this is optional
        todos.append(todo)
        write_todos("todos.txt", todos)
    elif user_action.startswith("show"):
        todos = get_todos("todos.txt")
        for index, item in enumerate(todos):
            item = item.strip("\n")
            row = f"{index + 1}-{item}"
            print(row)
    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:])
            number = number - 1
            todos = get_todos("todos.txt")
            new_todo = input("Enter new todo: ") + "\n"
            todos[number] = new_todo
            write_todos("todos.txt", todos)
        except ValueError:
            print("Your command is not valid")
            continue
    elif user_action.startswith("complete"):
        try:
            number = int(user_action[9:])
            todos = get_todos("todos.txt")
            todo_completed = todos[number-1].strip("\n")
            todos.pop(number - 1)
            write_todos("todos.txt", todos)
            print(f"Todo {todo_completed} is marked completed and removed from list")
        except IndexError:
            print("There is no item with that number")
            continue
    elif user_action.startswith("exit"):
        break
    else:
        print("Command is not valid")

print("Bye!")