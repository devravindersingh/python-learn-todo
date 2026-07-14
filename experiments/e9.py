# Experiments with BOOLEAN OPERATORS: `and`, `or`, `not`.
#
# Don't confuse Boolean OPERATORS (and / or / not) with Boolean
# DATA TYPES (True / False).
#
# `or` — True if at least one side is True:
#     if "add" in user_action or "more" in user_action:
#         # runs for "add ..." OR "more ..."
#
# `and` — True only when BOTH sides are True:
#     if "add" in user_action and "new" in user_action:
#         # only runs if BOTH "add" AND "new" are in the input.
#         # "add play chess" would NOT trigger this — no "new".
#         # "fix the door" wouldn't either — neither word.
#
# `not` — flips the value:
#     if not "add" in user_action:
#         # runs when "add" is NOT in the input