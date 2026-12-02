#!/usr/bin/env python
import sys

waypoints = "roygbv"

with open(sys.argv[1]) as f:
    for line in f:
        program = line.rstrip()

i = 0
dist = 0
for c in program:
    found = False
    while not found:
        i = (i + 1) % len(waypoints)
        dist += 1
        if waypoints[i] == c:
            found = True

print('Part 1:', dist)
