import FreeSimpleGUI as sg
import zip_extract as zip
sg.theme('DarkBlue2')

label1 = sg.Text("Select archive : ")
input1 = sg.Input()
choose_button1 = sg.FileBrowse("Choose File",key="archive")
label2 = sg.Text("Select dest dir: ")
input2 = sg.Input()
choose_button2 = sg.FolderBrowse("Choose Dir", key="folder")

extract_button = sg.Button("Extract",key="extract")
output_label = sg.Text(key="output", text_color="green")

window = sg.Window("Archive Extractor",
                   layout=[
                       [label1,input1, choose_button1],
                       [label2,input2, choose_button2],
                       [extract_button, output_label]]
                   )
while True:
    event, values = window.read()
    archive_path = values["archive"]
    dest_path = values["folder"]
    if archive_path and dest_path:
        zip.extract_archive(archive_path, dest_path)
        window['output'].update(value="Extraction completed")
    else:
        sg.popup("Please select an archive to extract")
window.close()