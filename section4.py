todos = []
while True:
    user_action = input("Type add, show, edit or exit: ").strip().lower()
    # user_action = user_action.lower()
    match user_action:
        case 'add':
            todo = input("Enter a todo: ")
            todos.append(todo)
        case 'show':
            for item in todos:
                print(item)
        case 'edit':
            #input funtion returns a str irrespective of the value entered
            index = int(input("Which todo you want to edit, Tell me the number : "))
            #List indexing
            if len(todos) >= index:
                replace_todo = input("Editing : Enter todo :")
                todos[index-1] = replace_todo
                print("Edit completed !! ")
            else:
                print("Todo doesnt exist for ", index)
        case 'exit':
            break

print("All Done,Bye!")