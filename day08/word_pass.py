#!/usr/bin/env python
import sys
from math import sqrt
from bisect import bisect_left

def get_round(arr, target):
    idx = bisect_left(arr, target)
    if idx < len(arr):
        if arr[idx] == target:
            return idx
        else:
            return idx-1
    return -1

def tri(n):
    return (n * n + n) // 2

def char_at(seed, i, starts):
    while i >= len(seed):
        round = get_round(starts, i)
#        print(f'{i=}, {round=}')
        if round == 0:
            i = 0
            break
        cur_start = len(seed) + tri(round-1)
        cur_end = len(seed) + tri(round)-1
        prev_start = round-1
        prev_end = round * 2 - 2
        delta = cur_end - i
        i = prev_start + delta
#        print(f'{i=}, {cur_start=}, {cur_end=}, {prev_start=}, {prev_end=}, {delta=}')
    return seed[i]

def main():
    with open(sys.argv[1]) as f:
        for line in f:
            toks = line.rstrip().split(' ')
            if toks[0] == 'Seed:':
                seed = toks[1]
            elif toks[1] == 'start:':
                start = int(toks[2])
            else:
                length = int(toks[2])

    # make a table of where each round starts
    len2 = len(seed)
    round = 0
    starts = []
    while True:
        starts.append(len2 + tri(round-1))
        if len2 + tri(round)-1 > start + 100000000000000 + len2:
            break
        else:
            round += 1
    starts.append(len2 + tri(round))

    part1 = ''.join([char_at(seed, i, starts) for i in range(start-1, start-1+length)])
    print('Part 1:', part1)
    
    start += 100000000000000
    part2 = ''.join([char_at(seed, i, starts) for i in range(start-1, start-1+length)])
    print('Part 2:', part2)
    
main()
