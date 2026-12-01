#!/usr/bin/env python
import sys
from collections import Counter
from math import prod

def main():
    c = Counter()
    with open(sys.argv[1]) as f:
        for line in f:
            c[int(line)] += 1

    ids = [x[0] for x in c.most_common()]
    print('Part 1:', prod(ids[0:3]))
    print('Part 2:', prod(ids[-3:]))

main()
