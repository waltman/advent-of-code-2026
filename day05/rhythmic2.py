#!/usr/bin/env python
# -*- lexical-binding: t; -*-
import sys
from collections import deque

class Fancy:
    def __init__(self):
        self.display = 0
        self.buttons = []

    def add_append(self, val):
        def append():
            tmp = self.display * 10 + val
            if tmp < 10000:
                self.display = tmp
            
        self.buttons.append(append)

    def add_mult(self, val):
        def mult():
            tmp = self.display * val
            if tmp < 10000:
                self.display = tmp
            
        self.buttons.append(mult)

    def add_div(self, val):
        def div():
            self.display //= val

        self.buttons.append(div)

    def add_replace(self, d1, d2):
        def replace():
            self.display = int(str(self.display).replace(d1, d2))
            
        self.buttons.append(replace)

    def add_oct(self):
        def octal():
            tmp = int(oct(self.display)[2:])
            if tmp < 10000:
                self.display = tmp
            
        self.buttons.append(octal)

    def add_bksp(self):
        def bksp():
            self.display //= 10

        self.buttons.append(bksp)

def main():
    microwave = Fancy()
    with open(sys.argv[1]) as f:
        for line in f:
            buttons = line.rstrip().split(' ')
            for button in buttons:
                cmd = button[1:-1]
                if cmd[0] == '*':
                    microwave.add_mult(int(cmd[1]))
                elif cmd[0] == '/':
                    microwave.add_div(int(cmd[1]))
                elif '->' in cmd:
                    microwave.add_replace(cmd[0], cmd[3])
                elif cmd == 'oct':
                    microwave.add_oct()
                elif cmd == 'bksp':
                    microwave.add_bksp()
                else:
                    microwave.add_append(int(cmd[0]))

    numbers = set()
    queue = deque([0])
    while queue:
        val = queue.popleft()
        numbers.add(val)
        for i in range(len(microwave.buttons)):
            microwave.display = val
            microwave.buttons[i]()
            if microwave.display not in numbers:
                queue.append(microwave.display)

    print('Part 2:', sum(numbers))

main()
