#!/usr/bin/env python
import sys
import re
from collections import deque

def main():
    part1 = 0
    colors = 'roygbv'

    with open(sys.argv[1]) as f:
        for line in f:
            regex = line.rstrip().replace('?','.')
            queue = deque()
            if regex[0] == '.':
                for c in colors:
                    queue.append(c)
            else:
                queue.append(regex[0])

            done = False
            while queue and not done:
                code = queue.popleft()
                output = code
                while len(output) < len(regex):
                    output += code
                if re.prefixmatch(regex, output):
                    print(regex, code, len(code))
                    part1 += len(code)
                    done = True
                else:
                    i = len(code)
                    if regex[i] == '.':
                        for c in colors:
                            queue.append(code + c)
                    else:
                        queue.append(code + regex[i])

    print('Part 1:', part1)
                        
main()
