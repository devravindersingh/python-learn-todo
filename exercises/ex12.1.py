# Create a function that converts liters to cubic meters knowing that 1000 liters make 1 cubic meter.

def convert_to_cubic_meters(litres):
    result = litres / 1000
    return result

value = float(input("Enter litres: "))
result = convert_to_cubic_meters(value)
print(f"{value} litres is {result} cubic meters")