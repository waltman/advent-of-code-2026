#!/usr/bin/env python
import sys
import numpy as np

def rotations(row, col, size):
    p1 = row,      col+size
    p2 = row+size, col+size
    p3 = row+size, col

    for _ in range(size-1):
        p1 = p1[0]+1, p1[1]-1
        p2 = p2[0],   p2[1]-2
        p3 = p3[0]-1, p3[1]-1
        yield p1, p2, p3

def main():
    with open(sys.argv[1]) as f:
        grid = np.array([[c for c in line.rstrip()] for line in f])
    nrows, ncols = grid.shape
    valid = lambda p: p[0] >=0 and p[0] < nrows and p[1] >= 0 and p[1] < ncols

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

    part2 = part1
    for row in range(nrows-1):
        for col in range(ncols-1):
            if grid[row,col] != '#':
                continue
            max_size = min(nrows, ncols)
            for size in range(1, max_size+1):
                for p1, p2, p3 in rotations(row, col, size):
                    if valid(p1) and grid[p1] == '#' and \
                       valid(p2) and grid[p2] == '#' and \
                       valid(p3) and grid[p3] == '#':

                       part2 += 1

    print('Part 2:', part2)
    
main()
