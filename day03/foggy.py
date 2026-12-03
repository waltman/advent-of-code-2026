#!/usr/bin/env python
import sys
import numpy as np

def main():
    with open(sys.argv[1]) as f:
        grid = np.array([[c for c in line.rstrip()] for line in f])
    nrows, ncols = grid.shape

    part1 = 0
    for row in range(nrows-1):
        for col in range(ncols-1):
            if grid[row,col] != '#':
                continue
            max_size = min(nrows-row, ncols-col)
            for size in range(1, max_size):
                if grid[row,col+size] == '#' and grid[row+size,col] == '#' and grid[row+size,col+size] == '#':
                    part1 += 1

    print('Part 1:', part1)

main()
