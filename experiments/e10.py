# Conceptual lecture — no new code is added to the todo app.
# It distinguishes the two main categories of errors in Python.
#
# 1. SYNTAX ERRORS
#    The interpreter (and your IDE) checks the code's grammar BEFORE
#    running anything. Missing brackets, missing colons, unterminated
#    strings, mis-indentation — all syntax errors. The interpreter
#    can't run a single line until the syntax is valid.
#
#    Example (won't even start):
#        if x = 5:           # SyntaxError — should be ==
#            print(x)
#
#    Modern IDEs like PyCharm show squiggly underlines for syntax
#    problems before you even hit run.
#
# 2. EXCEPTIONS (runtime errors)
#    The code is syntactically valid, so it starts running. The error
#    happens during execution when an operation doesn't make sense:
#
#        12.3 + "hi"         # TypeError
#        int("fix bug")      # ValueError
#        my_list[100]        # IndexError when the list is shorter
#        my_dict["missing"]  # KeyError when the key isn't there
#        open("nope.txt")    # FileNotFoundError
#
#    Exceptions are what `try/except` is for — you catch the specific
#    exception you anticipate and handle it gracefully (see the previous
#    lecture).
#
# Mental model: a grammar checker can flag misspellings (syntax errors)
# but can't tell you the email body is missing the attachment you
# promised (a logical/runtime issue). Same with Python — syntax checks
# happen first, then runtime exceptions.
