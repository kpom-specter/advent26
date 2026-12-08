SEED = "abcde"
START = 60
LENGTH = 8

def extend(string, step):
    return string[step-1:step+step-1][::-1]

world = SEED
step = 1
while len(world) < START + LENGTH:
    world += extend(world, step)
    step += 1

print(world[START-1:START+LENGTH-1])
