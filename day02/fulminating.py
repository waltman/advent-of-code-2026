#!/usr/bin/env python
import sys
from collections import Counter

waypoints = "roygbv"

# make a dictionary of the distance from each letter to each other letter
dists = dict()
for i in range(len(waypoints)):
    from_c = waypoints[i]
    for j in range(i+1, len(waypoints) + i + 1):
        to_c = waypoints[j % len(waypoints)]
        dists[(from_c,to_c)] = j - i

with open(sys.argv[1]) as f:
    for line in f:
        program = line.rstrip()

ctr = Counter([c for c in program])

dist = 0
last = 'r'
for c in program:
    dist += dists[last, c]
    last = c
print('Part 1:', dist)

dist2 = 0
done = False
c = 'r'
while not done:
    # stay on this color as long as possible
    dist2 += dists[c,c] * ctr[c]
    ctr[c] = 0

    # find the next best color to go to
    best = -1
    for c2 in waypoints:
        if ctr[c2] > 0 and dists[c, c2] > best:
            best = dists[c, c2]
            next_c = c2

    if best == -1:
        done = True
    else:
        c = next_c
        dist2 += best
        ctr[c] -= 1

print('Part 2:', dist2)
