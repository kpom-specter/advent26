from collections import deque

edges = []

with open("input.txt") as f:
    for line in f.read().splitlines():
        frm, edges_str = line.split("-")
        [edges.append((frm, to)) for to in edges_str.split(",")]

nodes = {}

for frm, to in edges:
    nodes.setdefault(frm, []).append(to)
    nodes.setdefault(to, []).append(frm)

corners, sides, middles = ({n: e for n, e in nodes.items() if len(e) == size} for size in (2, 3, 4))
pieces = corners | sides | middles


# For a given square, find a piece that is connected to two of it's neighbors, but not it
def find_southeast(neighbors, used):
    new_neighbors = [pieces[n] for n in neighbors if n not in used]
    se = set.intersection(*map(set, new_neighbors)) - set(used)
    return se.pop()

# Grab first corner, and that's going to be our current position, and paths lead out
pos, paths = next(iter(corners.items()))
used = [pos] # I probably over-used this; but it works :)

# I have n side pieces across 4 sides (side=n/4). The middle of that side is /2 + 1 corner piece
for step in range(0, int(len(sides) / 4 / 2) + 1):
    next_diagonal = find_southeast(pieces[pos], used)
    [used.append(p) for p in pieces[pos]]
    used.append(next_diagonal)
    pos = next_diagonal

# Given a pos and a piece subset (corners|sides|middles) and a list of visted
# nodes (path), give the list of directions I could go next
def next_pieces(pos, piece_subset, path):
    all_neighbors = pieces[pos]
    return set(all_neighbors).intersection(set(piece_subset)) - set(path)


if True or STEP_TWO:
    # Grab that first corner again
    pos, paths = next(iter(corners.items()))

    # Go whichever direction
    pos = paths.pop()

    puzzle_sides = []
    current_side = []

    while(pos):
        # Add the piece to our list
        current_side.append(pos)

        # See what other (side) pieces will fit. Should be 1 or 0
        next_candidates = next_pieces(pos, sides, current_side)
        if next_candidates:
            # If it's one, we put it on and add
            pos = next(iter(next_candidates))
        else:
            # Otherwise, we're turning a corener. Add the side to the finished list
            puzzle_sides.append(current_side)

            # Find the corner (same call, different subset to pick from)
            next_candidates = next_pieces(pos, corners, current_side)
            corner = next(iter(next_candidates))

            # Find the edges that we haven't seen yet
            next_candidates = next_pieces(corner, sides, current_side)
            if next_candidates:
                # Reset our current side
                current_side = []
                pos = next(iter(next_candidates))
            else:
                # We've made a full square.
                break


# For a give group (like a specfic edge) how far away is it
def distance_to_group(pos, group):
    queue = deque([(pos, 0)])
    seen = {pos}

    # While there's edgeges to explore
    while queue:
        pos, steps = queue.popleft()

        # If we found it, return how far away it is
        if pos in group:
            return steps

        # Otherwise add ever new neighbor as an explorer
        for neighbor in pieces[pos]:
            # We could limit it to just middles to explore less?
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append((neighbor, steps + 1))

refs = (1, (47, 30)), (2, (29, 59)), (3, (56, 35)), (2026, (0, 0))
X_OFFSET = 20
Y_OFFSET = 26
for n, (x, y) in refs:
    print(f"#{n}\t({x}, {y})")

    ds = [distance_to_group(str(n), set(p)) for p in puzzle_sides]
    print(f"\t({ds[3]}, {ds[0]}) (+ {X_OFFSET}, + {Y_OFFSET})")
    print(f"\t({ds[3] + X_OFFSET}, {ds[0] + Y_OFFSET})")

    print()
# The light with ID 1 goes at coordinates 47,30.  [43, ]
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.
