#!/usr/bin/env python
import sys
import numpy as np
from itertools import product
import networkx as nx

dirs = {"left":  np.array([0, -1]),
        "right": np.array([0,  1]),
        "up":    np.array([-1, 0]),
        "down":  np.array([ 1, 0]),
        }

valid = {"left":  ".FL-",
         "right": ".7J-",
         "up":    ".F7|",
         "down":  ".LJ|",
         }

trace = {("left", "right"): "-",
         ("left", "up"):    "J",
         ("left", "down"):  "7",
         ("right", "up"):   "L",
         ("right", "down"): "F",
         ("up", "down"):    "|",
         }

msec = {"|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
        }

def neighbors(grid, row, col):
    nrows, ncols = grid.shape
    for label, delta in dirs.items():
        pos = np.array([row, col] + delta)
        if pos[0] < 0 or pos[0] >= nrows or pos[1] < 0 or pos[1] >= ncols:
            continue
        if grid[pos[0],pos[1]] in valid[label]:
            yield label
        
def print_time(grid, row, col):
    if grid[row,col] in ".#":
        return 0
    else:
        return msec[grid[row,col]] * (1 + row + col * 1000)

def adjacent(row, col):
    yield((row-1, col))
    yield((row+1, col))
    yield((row, col-1))
    yield((row, col+1))

def main():
    with open(sys.argv[1]) as f:
        grid = np.array([[c for c in line.rstrip()] for line in f])
    nrows, ncols = grid.shape

    done = False
    while not done:
        done = True
        for r, c in product(range(nrows), range(ncols)):
            if grid[r,c] == '.':
                neighs = tuple(label for label in neighbors(grid, r, c))
                if len(neighs) == 2:
                    grid[r,c] = trace[neighs]
                    done = False
                else:
                    n_set = set(neighs)
                    for k,v in trace.items():
                        if n_set.issuperset(k):
                            dir1, dir2 = k
                            pos0 = np.array([r,c]) + dirs[k[0]]
                            pos1 = np.array([r,c]) + dirs[k[1]]
                            if grid[pos0[0],pos0[1]] != '.' and grid[pos1[0],pos1[1]] != '.':
                                grid[r,c] = v
                                done = False
                                break

#    print(grid)
    print('Part 1:', sum([print_time(grid, r, c) for r, c in product(range(nrows), range(ncols))]))

    # make a graph of the grid as it is after part 1
    G = nx.Graph()
    for r, c in product(range(nrows), range(ncols)):
        if grid[r,c] != '#':
            G.add_node((r,c))
            if grid[r,c] == '|':
                G.add_edge((r,c),(r-1,c))
                G.add_edge((r,c),(r+1,c))
            elif grid[r,c] == '-':
                G.add_edge((r,c),(r,c-1))
                G.add_edge((r,c),(r,c-1))
            elif grid[r,c] == 'F':
                G.add_edge((r,c),(r,c+1))
                G.add_edge((r+1,c),(r,c))
            elif grid[r,c] == '7':
                G.add_edge((r,c),(r,c-1))
                G.add_edge((r+1,c),(r,c))
            elif grid[r,c] == 'L':
                G.add_edge((r,c),(r,c+1))
                G.add_edge((r-1,c),(r,c))
            elif grid[r,c] == 'J':
                G.add_edge((r,c),(r,c-1))
                G.add_edge((r-1,c),(r,c))

    print(G)
    print('connected components')
    for cc in nx.connected_components(G):
        print(cc)

    print('open nodes')
    for node in G.nodes:
        if len(list(G.neighbors(node))) < 2:
            print(node, list(G.neighbors(node)))

    print('simple cycles')
    for sc in nx.simple_cycles(G):
        print(sc)

    stack = []
    for node in G.nodes:
        neighs = list(G.neighbors(node))
        if len(neighs) == 1:
            for position in adjacent(*neighs[0]):
                if position in G:
                    print(position)
            break
            
    
main()
