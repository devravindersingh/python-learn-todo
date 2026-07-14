def greet():
    message = "hello"
    new_message = message.capitalize()
    print("Hey Hey")
    return new_message

greeting = greet()
print(greeting)


# Use `return` when the caller needs the result. Use `print` only when
# you specifically want to display something.

# A function with no `return` (or just `return` by itself)
# implicitly returns NoneType object which is None.