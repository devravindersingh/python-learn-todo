filenames = ['doc.txt', 'report.txt', 'presentation.txt']
for filename in filenames:
    with open(f"{filename}.txt", "w") as file:
        file.write("Hello")