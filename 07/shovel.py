import math

map = {
    "at": {},
    "btwn": {},
    "rel": {}
}


with open("input.txt") as f:
    for line in f.read().splitlines():
        loc, at = line.split(" is ")

        if at.startswith("at"):
            x, y = at[3:].split(",")
            map['at'][loc] = (int(x), int(y))
        elif at.startswith("between"):
            coords = at[8:].split(" and ")
            map['btwn'][loc] = coords
        else:
            offset, target = at.split(" from ")
            x, y = offset.split(",")
            map['rel'][loc] = (target, (int(x), int(y)))

[print(k, v) for k, v in map.items()]


def find_location(target):
    if target in map['at']:
        print(f"at {target} ({map['at'][target]})")
        return map['at'][target]

    if target in map['btwn']:

        print(f"Loading {map['btwn'][target]}")
        s, e = [find_location(btwn) for btwn in map['btwn'][target]]

        map['at'][target] = (int((s[0] + e[0]) / 2), int((s[1] + e[1]) / 2))
        return map['at'][target]

    if target in map['rel']:
        print(f"moving {map['rel'][target]}")
        rel, (rel_x, rel_y) = map['rel'][target]
        x, y = find_location(rel)
        map['at'][target] = (rel_x + x, rel_y + y)
        return map['at'][target]

print(find_location("SHOVEL"))
