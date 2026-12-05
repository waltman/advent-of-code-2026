#!/usr/bin/env python
# -*- lexical-binding: t; -*-
import sys
from itertools import product

class Fancy:
    def __init__(self):
        self.display = 0
        self.buttons = []

    def add_append(self, val):
        def append():
            self.display = self.display * 10 + val
            
        self.buttons.append(append)

    def add_mult(self, val):
        def mult():
            self.display *= val
            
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
            self.display = int(oct(self.display)[2:])
            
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

    numbers = set([0])
    for prod in product(range(len(microwave.buttons)), repeat=3):
        microwave.display = 0
        for i in prod:
            microwave.buttons[i]()
        numbers.add(microwave.display)

    print('Part 1:', sum(numbers))

main()
