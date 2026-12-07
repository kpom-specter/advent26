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


print(pos)
