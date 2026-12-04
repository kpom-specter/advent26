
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

total = 0
for barcode in barcodes:
    print("Checking", "".join(barcode), end=" -> ")

    instruction_size = 1
    while not test_pattern(barcode[0:instruction_size], barcode):
        instruction_size += 1

    print(instruction_size)
    total += instruction_size

print(total)
