todos = []
while True:
    user_action = input("Type add, show, edit, complete or exit: ").strip().lower()
    # user_action = user_action.lower()
    match user_action:
        case 'add':
            todo = input("Enter a todo: ")
            todos.append(todo)
        case 'show':
            #enumerate() funtion adds index funtionality to a for loop
            for index,item in enumerate(todos):
                row = f"{index+1}-{item}"
                print(row)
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
        case 'complete':
            number = int(input("Enter the number corresponding to completed todo:"))
            completed_todo = todos.pop(number-1)
            print(f"{completed_todo} is marked completed")
        case 'exit':
            break

print("All Done,Bye!")