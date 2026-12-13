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

def inv_tri(n):
    tmp = int(sqrt(n))
    while True:
        if (result:= tri(tmp)) == n:
            return tmp
        elif result > n:
            return tmp-1
        else:
            tmp += 1

def char_at(seed, n):
    print(f'char_at, {seed=}, {n=}')
    if n < 0:
        print(f'invalid {n=}')
        return
    elif n < len(seed):
        return seed[n]
    else:
        tri2 = inv_tri(n + len(seed)+1)
#        tri2 = inv_tri(n)
        cur_end = len(seed) + tri(tri2) - 1
        prior_end = tri2 * 2 - 2
        delta = cur_end - n
        print(f'{tri2=}, {cur_end=}, {delta=}, {prior_end=}')
        return char_at(seed, prior_end-delta)        
#        return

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

    # i = 0
    # #length = 200
    save_seed = seed
    # while len(seed) < start + length:
    #     seed += seed[i:2*i+1][::-1]
    #     i += 1

    # print('Part 1:', seed[start-1:start-1+length])
    # print(seed)
    # for i in range(1, 12):
    #     print('tri', i, tri(i))
    # for i in range(1,70):
    #     print(i, inv_tri(i), tri(inv_tri(i)))

    len2 = len(save_seed)
#     # n = 1
#     # while tri(n) + len2 < start + length:
#     #     n += 1
#     # print('n =', n)
#     # cur_start = len2 + tri(n-1)
#     # cur_end = len2 + tri(n) - 1
#     # part2 = ''
#     # for i in range(length-1. -1, -1):
#     #     j = start + i-1
#     #     n2 = n
#     #     print('testing', j, 'i =', i)
#     #     while j >= len2:
#     #         if prev_start <= j <= prev_end:
#     #             prior_start = n2-2
#     #             prior_end = (n2-1)*2 - 2
#     #         else:v
#     #             prior_start = n2-1
#     #             prior_end = n2 * 2 - 2
#     #         print(f'{prior_end=}')
#     #         j = prior_end - i
#     #         # figure out new n2
#     #         n2 = 0
#     #         while tri(n2) < j:
#     #             n2 += 1
#     #         n2 -= 1
#     #         print(f'{n2=} {j=}')

#     #     print(save_seed[j])
#     #     part2 += save_seed[j]

    # print(char_at(save_seed, 10))
    # for i in range(59, 59+9):
    #     print(char_at(save_seed, i))
# #     print('Part2:', part2)
#    for round in range(12):
    round = 0
    starts = []
    while True:
        starts.append(len2 + tri(round-1))
#        print(round, len2 + tri(round-1), len2 + tri(round)-1, round-1, round*2-2)
        if len2 + tri(round)-1 > start + 100000000000000 + len2:
            break
        else:
            round += 1
    starts.append(len2 + tri(round))

    part1 = ''
    for i in range(start-1, start-1+length):
        j = i
        while j >= len2:
            round = get_round(starts, j)
            print(f'{j=}, {round=}')
            if round == 0:
                j = 0
                break
            cur_start = len2 + tri(round-1)
            cur_end = len2 + tri(round)-1
            prev_start = round-1
            prev_end = round * 2 - 2
            delta = cur_end - j
            j = prev_start + delta
            print(f'{j=}, {cur_start=}, {cur_end=}, {prev_start=}, {prev_end=}, {delta=}')
        print(save_seed[j])
        part1 += save_seed[j]
    print('Part 1:', part1)
    
    part2 = ''
    start += 100000000000000
    for i in range(start-1, start-1+length):
        j = i
        while j >= len2:
            round = get_round(starts, j)
            print(f'{j=}, {round=}')
            if round == 0:
                j = 0
                break
            cur_start = len2 + tri(round-1)
            cur_end = len2 + tri(round)-1
            prev_start = round-1
            prev_end = round * 2 - 2
            delta = cur_end - j
            j = prev_start + delta
            print(f'{j=}, {cur_start=}, {cur_end=}, {prev_start=}, {prev_end=}, {delta=}')
        print(save_seed[j])
        part2 += save_seed[j]
    print('Part 2:', part2)
    
main()
