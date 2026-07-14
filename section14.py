#modularising the code
# from functions import get_todos, write_todos
# if you have less functions in the imported modules than, its ok to import like above
# but if too many functions than, can just do -
# import functions -> and then access the module functions by functions.get_todos()
from modules import functions

while True:
    user_action = input("Type add, show, edit, complete or exit: ")
    user_action = user_action.strip()
    if user_action.startswith("add"):
        todo = user_action[4:] + "\n"
        todos = functions.get_todos()
        todos.append(todo)
        functions.write_todos(todos)
    elif user_action.startswith("show"):
        todos = functions.get_todos()
        for index, item in enumerate(todos):
            item = item.strip("\n")
            row = f"{index + 1}-{item}"
            print(row)
    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:])
            number = number - 1
            todos = functions.get_todos()
            new_todo = input("Enter new todo: ") + "\n"
            todos[number] = new_todo
            functions.write_todos(todos)
        except ValueError:
            print("Your command is not valid")
            continue
    elif user_action.startswith("complete"):
        try:
            number = int(user_action[9:])
            todos = functions.get_todos()
            todo_completed = todos[number-1].strip("\n")
            todos.pop(number - 1)
            functions.write_todos(todos)
            print(f"Todo {todo_completed} is marked completed and removed from list")
        except IndexError:
            print("There is no item with that number")
            continue
    elif user_action.startswith("exit"):
        break
    else:
        print("Command is not valid")

print("Bye!")