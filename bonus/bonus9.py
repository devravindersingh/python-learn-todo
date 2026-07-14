#know the password strength
pwd = input("Enter new password")
result = {} # list with curly brackets {} - it's a dictionary
# use dictionary when the data in lists is not representing same thing.
if len(pwd) >=8:
    result["length"] = True
else:
    result["length"] = False

digit = False
for i in pwd:
    if i.isdigit():
        digit = True
        break
result["digits"] = digit

uppercase = False
for i in pwd:
    if i.isupper():
        uppercase = True
        break
result["upper-case"] = uppercase

print(result)
print(result.values())
if all(result.values()) :
    print("Strong Password")
else:
    print("Weak Password")


