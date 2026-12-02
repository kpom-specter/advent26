import math

PATTERN = "roygbv"

def sort_path(path):
    # This is a cheat. The answer is go to all $starting-color
    # then in reverse order. I just created the new program string
    # based on that.
    LONG_PATTERN = "rvbgyo"
    return "".join([ p*path.count(p) for p in LONG_PATTERN])

distance = 0
program = None
with open("input.txt") as f:
    program = f.read().splitlines().pop()

program = sort_path(program)

prev = 1
# n is the # in the pattern
for n in [PATTERN.index(d) + 1 for d in program]:
    # if n is before/at the previous step
    if n <= prev:
        # travel to the end of or word
        distance += (len(PATTERN) - prev)
        # travel to the nth char
        distance += n
    else:
        # travel from prev to n steps
        distance += n - prev
    prev = n

print(distance)
