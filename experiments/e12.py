# Experiments on functions and arguments.
#
# --- Experiment 1: typo in argument value ---
# If you call `get_todos("todos1.txt")` (a file that doesn't exist), the
# program crashes with FileNotFoundError at the `open()` line INSIDE
# the function — line 3 of the script. The traceback also points to
# the CALL site (line ~20) so you can see where the bad value was
# passed in.
#
# Reading tracebacks: the FIRST line of the trace is where execution
# started, the LAST line is the actual error. The error message tells
# you what went wrong (`No such file or directory: 'todos1.txt'`).
#
# --- Experiment 2: arguments are local variables ---
# The parameter (e.g. `file_path`) is just a local variable inside the
# function. You can reassign it without affecting the outside world:
#
#     def get_todos(file_path):
#         file_path = "something_else.txt"   # only changes local
#         with open(file_path, "r") as f:
#             return f.readlines()
#
# Outside the function, whatever variable you passed in is unchanged.
#
# --- Experiment 3: positional vs. keyword arguments ---
# When a function takes multiple parameters, the order of positional
# arguments matters:
#
#     write_todos("todos.txt", todos)        # positional, correct
#     write_todos(file_path="todos.txt", todos_arg=todos)  # keyword
#     write_todos(todos_arg=todos, file_path="todos.txt")  # keyword, any order
#
# Mixing them: positionals must come BEFORE keywords. This is invalid:
#     write_todos(file_path="todos.txt", todos)   # SyntaxError
