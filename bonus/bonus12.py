#decoupling

feet_inches = input("Enter feet and inches: ")

def convert(feet_inches):
    list = feet_inches.split(" ")
    feet = float(list[0])
    inches = float(list[1])
    meter = feet * 0.3048 + inches * 0.0254
    # return f"{feet} feet and {inches} inches is equal to {meter} meter"
    # try to never return a big string, try to return only values, so that it
    # can be used to future code without issue
    return meter

result = convert(feet_inches)
if result > 1:
    print("kid can use the slide")
else:
    print("kids is too small")
