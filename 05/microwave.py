from functools import partial

# [0->2]  [1->9]
def swap(value, frm, to):
    return int(str(value).replace(str(frm), str(to)))

# [*7] [*5]
def multiply(value, factor):
    return value * factor

# [/2]
def divide(value, divisor):
    return int(value/divisor)

# [9]  [8]
def append(value, addition):
    if value == 0:
        return addition
    return int(f"{value}{addition}")

# [bksp]
def backspace(value):
    if value <=9:
        return 0
    return int(f"{str(value)[:-1]}")

# [oct]
def octal(value):
    return int(str(oct(value))[2:])

buttons = [
    partial(swap, frm=0, to=2),
    partial(swap, frm=1, to=9),
    partial(multiply, factor=7),
    partial(multiply, factor=5),
    partial(divide, divisor=2),
    partial(append, addition=9),
    partial(append, addition=8),
    partial(backspace),
    partial(octal)
]

BUDGET = 3
outcomes = {"s": 0}
def walk_buttons(path="s"):

    for i, button in enumerate(buttons):
        new_path = f'{path}{i}'
        outcomes[new_path] = button(outcomes[path])
        if len(new_path) <= BUDGET:
            walk_buttons(new_path)

walk_buttons()
print(sum(set(outcomes.values())))
