#!/usr/bin/env python
import sys
import re
from collections import deque, Counter

def code_len(regex):
    colors = 'roygbv'
    queue = deque()
    if regex[0] == '.':
        for c in colors:
            queue.append(c)
    else:
        queue.append(regex[0])

    while queue:
        code = queue.popleft()
        output = code
        while len(output) < len(regex):
            output += code
        if re.prefixmatch(regex, output):
            break
        else:
            i = len(code)
            if regex[i] == '.':
                for c in colors:
                    queue.append(code + c)
            else:
                queue.append(code + regex[i])

    return len(code)

def code_len2(regex):
    for plen in range(1, len(regex)):
        pgm = regex[:plen]
        pgms = []
        for j in range(plen, len(regex), plen):
            pgms.append(regex[j:j+plen])
        ok = True
        for i in range(plen):
            if pgm[i] == '.': # everything else at this position has to be a . or only one other color
                colors = set()
                for p2 in pgms:
                    if i >= len(p2):
                        continue
                    if p2[i] != '.':
                        colors.add(p2[i])
                if len(colors) > 1:
                    ok = False
                    break
            else: # everything else at this position has to be this color or a .
                for p2 in pgms:
                    if i >= len(p2):
                        continue
                    if p2[i] not in {'.', pgm[i]}:
                        ok = False
                        break
        if ok:
            return plen

    return 0
            

def main():
    part1 = 0
    regex2 = ''

    with open(sys.argv[1]) as f:
        for line in f:
            regex = line.rstrip().replace('?','.')
            regex2 += regex
            part1 += code_len(regex)
#            part1 += code_len2(regex)

    print('Part 1:', part1)
    print('Part 2:', code_len2(regex2))
                        
main()
