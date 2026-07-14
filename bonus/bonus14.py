# more decoupling
from bonus.parsers14 import parse, convert

feet_inches = input("Enter feet and inches: ")

f, i = parse(feet_inches) # insane mechanics python holy shit!!!
print("f1",f, i)
result = convert(f, i)
if result > 1:
    print("kid can use the slide")
else:
    print("kids is too small")
