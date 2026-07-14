with open("../extra_files/doc.txt", "r") as file:
    print(file.read())

with open("../extra_files/doc.txt") as file: # by default is r - read is used 
    print(file.read())