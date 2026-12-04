
COLORS = ['r','o','y','g','b','v']
WILDCARD = '?'
barcodes = []

with open("input.txt") as f:
    for line in f.read().splitlines():
        barcodes.append(line)

def test_pattern(pattern, phrase):
    for i, ch in enumerate(phrase):
        pattern_ch = pattern[i % len(pattern)]
        if ch != WILDCARD and ch != pattern_ch and pattern_ch != WILDCARD:
             return False

    # If we have a real pattern (non-wildcard) we're successful
    if WILDCARD not in pattern:
        return True

    # We need to see if there's a non-wildcard pattern
    for color in COLORS:
        # YAY Recurrsion! (see L22)
        if test_pattern(pattern.replace(WILDCARD, color, 1), phrase):
            return True

    # We've exhausted our options, must not be a match
    return False

def test_pattern_parts(size, phrase):

    # Pad the phrase so that it can have anything at the end.
    if len(phrase) % size != 0:
        for _ in range(0, size - (len(phrase) % size)):
            phrase += WILDCARD

    # make the phrase a list of parts
    # ex: "rgbrgbrgbr" --size=2--> ['r', 'g'], ['b', 'r'], ['g', 'b'], ['r', 'g'], ['b', 'r']
    #                  --size=3--> ['r', 'g', 'b'], ['r', 'g', 'b'], ['r', 'g', 'b'], ['r', '%', '%']
    phrase_parts = [[x for x in phrase[i: i + size]] for i in range(0, len(phrase), size)]

    # Zip rotates the list, giving us `size` lists of `size`th positions of each one
    # ex:   --size=2--> ('r', 'b', 'g', 'r', 'b'), ('g', 'r', 'b', 'g', 'r')
    #       --size=3-->('r', 'r', 'r', 'r'), ('g', 'g', 'g', '?'), ('b', 'b', 'b', '?')
    zipped_parts = list(zip(*phrase_parts))

    # De-depulicate and strip WILDCARDS
    # ex:   --size=2--> ('r', 'b', 'g'), ('g', 'r', 'b')
    # ex:   --size=3--> ('g'), ('r'), ('b')
    ch_by_pattern = [[x for x in set(z) if x != WILDCARD] for z in zipped_parts]

    # If every ch_by_pattern is 1 or fewer (ie, all wildcards that were removed)
    if all([len(ch) <= 1 for ch in ch_by_pattern]):
        return True

    # Otherwise keep trying
    return False

total = 0

# Part 2, join the barcodes
barcodes = ["".join(barcodes)]

for barcode in barcodes:

    instruction_size = 1
    while not test_pattern_parts(instruction_size, barcode):
        instruction_size += 1

    total += instruction_size

print(total)
