def parse(f_i):
    f_i_list = f_i.split(" ")
    feet = float(f_i_list[0])
    inches = float(f_i_list[1])
    return feet, inches


def convert(feet, inches):
    meters = feet * 0.3048 + inches * 0.0254
    return meters

a = 7
b = 7
print(a==b)
