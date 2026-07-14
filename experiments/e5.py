mystring = "master"
mylist = [24, 25, 56, 90, 78]
print(len(mystring))
print(len(mylist))

mylist = ['a', 'b', 'c', 'd']
for item in mylist:
    print(len(mylist))

mylist = ['a', 'e', 'z', 'd']
mylist.sort()
print(mylist)

measurements = [177.8, 175.8, 166.9, 182.5]
measurements.sort()
for x in measurements:
    print(x)


#     >>> a = ["a", "b", "c"]
#     >>> list(enumerate(a))
#     [(0, 'a'), (1, 'b'), (2, 'c')]
#
# So `for i, item in enumerate(a):` is really `for i, item in [(0, 'a'),
# (1, 'b'), (2, 'c')]:` — each iteration unpacks one tuple.
#
# enumerate works on strings too:
#
#     >>> list(enumerate("hello"))
#     [(0, 'h'), (1, 'e'), (2, 'l'), (3, 'l'), (4, 'o')]
#
# But converting an enumerate object to a string with `str()` doesn't do
# anything useful — you just get a string representation of the object
# itself ("<enumerate object at 0x...>"), not the items inside.
