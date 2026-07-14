# in python only multiple is possible on strings but not other operands , add, sub, div etc
a = "s" * 10 # 'ssssssssss' 10

b = "10"
float_c = float(b) # 10.0
int_c = int(b) #10

c = 10.1 # c is a float- implit type matching from python
d = 10 # d is a int - same as above

e = str(c) # e is a string - '10.1'

mylist = ['a', 'b', 'c']
mylist.__setitem__(0, e)
print(mylist)
mylist.__getitem__(2)
