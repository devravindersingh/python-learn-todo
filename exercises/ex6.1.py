with open("members.txt", "a") as file:
    content = input("Add a new member: ")
    file.write(content)