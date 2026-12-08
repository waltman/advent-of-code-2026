#!/usr/bin/env python
import sys
import numpy as np

def main():
    position = dict()
    unknowns = set()

    with open(sys.argv[1]) as f:
        for line in f:
            toks = line.rstrip().split(' ')
            if toks[2] == 'at':
                position[toks[0]] = np.array([int(x) for x in toks[-1].split(',')])
            elif toks[2] == 'between':
                unknowns.add(('between', toks[0], toks[3], toks[5]))
            else:
                delta = tuple((int(x) for x in toks[2].split(',')))
                unknowns.add(('dist', toks[0], delta, toks[4]))

    while 'SHOVEL' not in position:
        to_remove = set()
        for params in unknowns:
            if params[0] == 'dist':
                if params[-1] in position:
                    position[params[1]] = position[params[-1]] + np.array(params[2])
                    to_remove.add(params)
                elif params[1] in position:
                    position[params[-1]] = position[params[1]] - np.array(params[2])
                    to_remove.add(params)
            else:
                if params[2] in position and params[3] in position:
                    position[params[1]] = (position[params[2]] + position[params[3]]) // 2
                    to_remove.add(params)
                elif params[1] in position:
                    if params[2] in position:
                        position[params[3]] = 2 * position[params[1]] - position[params[2]]
                        to_remove.add(params)
                    elif params[3] in position:
                        position[params[2]] = 2 * position[params[1]] - position[params[3]]
                        to_remove.add(params)
        unknowns -= to_remove

    print('Part 1:', position['SHOVEL'])
    for params in unknowns:
        if params[0] == 'between':
            known = []
            if params[1] in position:
                known.append(1)
            else:
                known.append(0)
            if params[2] in position:
                known.append(1)
            else:
                known.append(0)
            if params[3] in position:
                known.append(1)
            else:
                known.append(0)
            print(known)
        else:
            known = []
            if params[1] in position:
                known.append(1)
            else:
                known.append(0)
            if params[-1] in position:
                known.append(1)
            else:
                known.append(0)
            print(known)

main()
