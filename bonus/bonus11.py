def get_average():
    with open("files/data.txt", "r") as file:
        data = file.readlines()
    values = data[1:]
    values = [float(i) for i in values]
    avr = sum(values) / len(values)
    print(max(values))
    return avr



average = get_average()
print(average)