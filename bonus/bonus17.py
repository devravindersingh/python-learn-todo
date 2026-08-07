import FreeSimpleGUI as sg
from zip_creator import make_archive

label1 = sg.Text("Select files to compress")
input1 = sg.Input()
choose_button1 = sg.FilesBrowse("Choose", key="files")

label2 = sg.Text("Select destination folder")
input2 = sg.Input()
choose_button2 = sg.FolderBrowse("Choose", key="folder")

compress_button = sg.Button("Compress", key="compress")
output_label = sg.Text("", key="completed", text_color="yellow")
window = sg.Window("File Compress", [
    [label1, input1, choose_button1],
    [label2, input2, choose_button2],
    [compress_button, output_label]], background_color="grey")

while True:
    event, values = window.read()
    match event:
        case sg.WIN_CLOSED:
            break
        case "compress":
            filepaths = values['files'].split(";") if values['files'] else []
            folder = values['folder']

            if filepaths and folder:
                make_archive(filepaths, folder)
                window["completed"].update(value="File compressed successfully")
            elif not filepaths:
                window["completed"].update(value="Error: Please select files to compress.")
            elif not folder:
                window["completed"].update(value="Error: Please select a destination folder.")
window.close()