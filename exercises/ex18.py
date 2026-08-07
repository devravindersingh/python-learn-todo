import FreeSimpleGUI as sg

sg.theme("Dark")

FEET_MUl = 0.3048
INCES_MUL = 0.0254
label1 = sg.Text("Enter feet:")
input1 = sg.Input(key="feet")
label2 = sg.Text("Enter inches:")
input2 = sg.Input(key="inches")
button1 = sg.Button("Convert", key="convert")
result = sg.Text("", key="result")
exit_button = sg.Button("Exit", key="exit")

window = sg.Window("Convertor", layout=[
    [label1, input1],
    [label2, input2],
    [button1, exit_button, result]
])

while True:
    event, values = window.read()
    match event:
        case sg.WIN_CLOSED:
            break
        case "exit":
            break
        case "convert":
            if values["feet"] and values["inches"]:
                res = float(values["feet"]) * FEET_MUl + float(values["inches"]) * INCES_MUL
                window["result"].update(value = f"{res}m")
            else:
                window["result"].update(value = "Error, Values not provided!!!!!")

window.close()