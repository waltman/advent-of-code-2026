#!/usr/bin/env python
import sys
import re
from collections import deque

def code_len(regex):
    colors = 'roygbv'
    queue = deque()
    if regex[0] == '.':
        for c in colors:
            queue.append(c)
    else:
        queue.append(regex[0])

    done = False
    while queue:
        code = queue.popleft()
 #       print(len(code), len(queue), code)
        output = code
        while len(output) < len(regex):
            output += code
        if re.prefixmatch(regex, output):
            print(regex, code, len(code))
            return len(code)
        else:
            i = len(code)
            if regex[i] == '.':
                for c in colors:
                    ok = True
                    print('testing', regex, c)
                    for j in range(i, len(regex), i+1):
                        if regex[j] not in [c, '.']:
                            ok = False
                            break
                    if ok:
                        queue.append(code + c)
            else:
                queue.append(code + regex[i])

def main():
    part1 = 0
    regex2 = ''

    with open(sys.argv[1]) as f:
        for line in f:
            regex = line.rstrip().replace('?','.')
            regex2 += regex
            part1 += code_len(regex)

    print('Part 1:', part1)
#    print(regex2)
#    print('Part 2:', code_len(regex2))
                        
main()
