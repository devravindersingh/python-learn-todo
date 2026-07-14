# more decoupling

feet_inches = input("Enter feet and inches: ")

def parse(f_i):
    f_i_list = f_i.split(" ")
    feet = float(f_i_list[0])
    inches = float(f_i_list[1])
    return feet, inches


def convert(feet, inches):
    meters = feet * 0.3048 + inches * 0.0254
    return meters

f, i = parse(feet_inches) # insane mechanics python holy shit!!!
print("f1",f, i)
result = convert(f, i)
if result > 1:
    print("kid can use the slide")
else:
    print("kids is too small")
