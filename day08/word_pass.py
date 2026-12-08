#!/usr/bin/env python
import sys

with open(sys.argv[1]) as f:
    for line in f:
        toks = line.rstrip().split(' ')
        if toks[0] == 'Seed:':
            seed = toks[1]
        elif toks[1] == 'start:':
            start = int(toks[2])
        else:
            length = int(toks[2])

i = 0
while len(seed) < start + length:
    seed += seed[i:2*i+1][::-1]
    i += 1

print('Part 1:', seed[start-1:start-1+length])
