filenames = ['a.txt', 'b.txt', 'c.txt']
for filename in filenames:
    with open(filename, "r") as file:
        print(file.read())