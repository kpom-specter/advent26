from itertools import combinations

# Turn the text into a character map
forest = []
with open("input.txt") as f:
    for line in f.read().splitlines():
        forest.append([c for c in line])

# Turn the characters into a list of only the hits
#  ex:  `..##.` -> [2,3]
rows = []
for r, row in enumerate(forest):
    numbers = []
    for c, col in enumerate(row):
        if col == "#":
            numbers.append(c)
    rows.append(numbers)


count = 0
# For each row
for r, row in enumerate(rows):
    # Find every two character combination
    for x1, x2 in combinations(row, 2):

        # See how big the size of the square is
        size = x2 - x1

        # do we even have that many more rows?
        if r + size < len(rows):
            target_row = rows[r + size]
            # Does that have hits at x1 and x2
            if x1 in target_row and x2 in target_row:
                count += 1

print(count)
