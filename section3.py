todos = []
while True:
    user_action = input("Type add, show or exit: ").strip().lower()
    # user_action = user_action.lower()
    match user_action:
        case 'add':
            todo = input("Enter a todo: ")
            todos.append(todo)
        case 'show':
            for item in todos:
                print(item)
        case 'exit':
            break

print("All Done,Bye!")