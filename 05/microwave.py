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

outcomes = {"s": 0}

unexplored_paths = ['s']

def walk_buttons(path="s"):
    for i, button in enumerate(buttons):
        new_path = f'{path}{i}'

        # If we press the button, what would it be
        button_press = button(outcomes[path])

        # If it's a valid press
        if button_press <= 9999:
            # If we already have seen this and have it in outcomes, skip it
            if button_press not in outcomes.values():
                outcomes[new_path] = button_press
                unexplored_paths.append(new_path)

# I'm not entirely sure why this works and recursively didn't, but it's late.
while unexplored_paths:
    walk_buttons(unexplored_paths.pop())

print(sum(set(outcomes.values())))
