#!/usr/bin/env python
import sys
from collections import Counter
from math import prod

def main():
    with open(sys.argv[1]) as f:
        c = Counter([int(line) for line in f])

    ids = [x[0] for x in c.most_common()]
    print('Part 1:', prod(ids[0:3]))
    print('Part 2:', prod(ids[-3:]))

main()
