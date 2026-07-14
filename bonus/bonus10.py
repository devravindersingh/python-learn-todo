try:
    width = float(input("Enter rectange width: "))
    length = float(input("Enter rectange length: "))
    if width == length:
        exit("That looks like a square") # exits by raising system level exception first. 
    area = width * length
    print(area)
except ValueError:
    print("Please enter a number.")