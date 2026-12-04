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

    while queue:
        code = queue.popleft()
        output = code
        while len(output) < len(regex):
            output += code
        if re.prefixmatch(regex, output):
            print(regex, code, len(code))
            break
        else:
            i = len(code)
            if regex[i] == '.':
                for c in colors:
                    queue.append(code + c)
            else:
                queue.append(code + regex[i])

    return len(code)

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
