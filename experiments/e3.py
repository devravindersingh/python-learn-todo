todos = []
while True:
    user_action = input("Type add, show or exit: ").strip().lower()
    # user_action = user_action.lower()
    match user_action:
        case 'add':
            todo = input("Enter a todo: ")
            todos.append(todo)
        case 'show' | 'display': # bitwise OR
            for item in todos:
                item = item.title()
                print(item)
        case 'exit':
            break
        case _: # convention to use for default case
            print("Hey, wrong option")

print("All Done,Bye!")