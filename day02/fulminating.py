#!/usr/bin/env python
import sys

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

dist = 0
last = 'r'
for c in program:
    dist += dists[last, c]
    last = c
print('Part 1:', dist)
