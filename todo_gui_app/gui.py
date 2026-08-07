import functions
import FreeSimpleGUI as sg
import time
import os

if not os.path.exists('todos.txt'):
    with open("todos.txt", "w") as file:
        pass

sg.theme('DarkBlue')

clock = sg.Text("", key="clock")
label = sg.Text("Type in a to-do")
input_box = sg.InputText(tooltip="Enter todo", key="todo")
add_button = sg.Button(key="add", image_source="add.png", size=4, mouseover_colors="LightBlue2")
listbox = sg.Listbox(values=functions.get_todos(), key="todos",
                     enable_events=True, size=(35,10))
edit_button = sg.Button("Edit",key="edit")
complete_button = sg.Button(key="complete", image_source="complete.png", size=8, mouseover_colors="LightBlue2")
exit_button = sg.Button("Exit", key="exit")
window = sg.Window('My To-Do App',
                   layout=[[clock],[label],
                           [input_box, add_button],
                           [listbox, edit_button, complete_button],
                           [exit_button]],
                   font=('Helvetica', 20))
while True:
    event, values = window.read(timeout=100)
    window['clock'].update(value=time.strftime("%b %d, %Y %I:%M:%S"))
    match event:
        case 'exit':
            break
        case sg.WIN_CLOSED:
            break
        case "add":
            todos = functions.get_todos()
            new_todo = values['todo'] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
            window['todos'].update(values=todos)
        case "edit":
            if values['todos']:
                todo_to_edit = values['todos'][0]
                new_todo = f"{values['todo'].strip()}\n"
                todos = functions.get_todos()
                index = todos.index(todo_to_edit)
                todos[index] = new_todo
                functions.write_todos(todos)
                window['todos'].update(values=todos)
                window['todo'].update(value="")
            else:
                sg.popup("Please select an item to edit.")
        case "complete":
            try:
                todo_to_complete = values['todos'][0]
                todos = functions.get_todos()
                todos.remove(todo_to_complete)
                functions.write_todos(todos)
                window['todos'].update(values=todos)
                window['todo'].update(value="")
            except IndexError:
                sg.popup("Please select an item to mark complete.")
        case "todos":
            window['todo'].update(value=values['todos'][0])
window.close()