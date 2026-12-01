import math

TARGET_COUNT = 3
SEARCHING_HIGHEST = False


gizmos = {}
with open("input.txt") as f:
    for line in f.read().splitlines():
        id = int(line)
        gizmos[id] = gizmos.get(id, 0) + 1

counts = {}
for gizmo, count in gizmos.items():
    counts.setdefault(count, []).append(gizmo)

targets = []
sorted_dict = dict(sorted(counts.items(), reverse=SEARCHING_HIGHEST))

for target, value in sorted_dict.items():

    targets += value
    if len(targets) >= TARGET_COUNT:
        break

print(math.prod(targets))
