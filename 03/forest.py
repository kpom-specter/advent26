from itertools import combinations
PART_ONE = False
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
    if PART_ONE:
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
    else:
        tilt_candidates = []

        # For every hit in this row
        for x in row:
            # find every lower row
            for f_row_id, f_row in enumerate(rows[r:]):
                for c in f_row:
                    # and every right-more hit for each of those rows
                    if c > x:
                        tilt_candidates.append(((r, x), (f_row_id + r, c)))

            for p1, p2 in tilt_candidates:
            # p1 is always left and up of p2 (see above)
            x_distance = p2[1] - p1[1] # How far right we traveled from p1 to p2
            y_distance = p2[0] - p1[0] # How far down we traveled from p1 to p2

            # If we know the length of any one line, we know where the squares
            # must be for that line. It's the same distance away, rotated 90 degrees
            p3 = (p2[0] + x_distance, p2[1] - y_distance)
            p4 = (p1[0] + x_distance, p1[1] - y_distance)

            # If we know where those points must be, load those rows if we have them
            if p3[0] < len(rows) and p4[0] < len(rows):
                p3_target_row = rows[p3[0]]
                p4_target_row = rows[p4[0]]

                # Does that have hits at p3 and p4 for those rows
                if p3[1] in p3_target_row and p4[1] in p4_target_row:
                    count += 1

print(count)
