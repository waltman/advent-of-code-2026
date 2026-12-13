#!/usr/bin/env python
import sys
from operator import lt, gt

class Computer:
    def __init__(self):
        self.acc = 0
        self.cmds = []
        self.ops = {
            '<': lt,
            '>': gt,
        }


    def add_plus(self, val):
        def plus():
            self.acc += val
        self.cmds.append(plus)

    def add_minus(self, val):
        def minus():
            self.acc = val - self.acc
        self.cmds.append(minus)

    def add_plus_if(self, val1, op, val2):
        def plus_if():
            if self.ops[op](self.acc, val2):
                self.acc += val1
        self.cmds.append(plus_if)

    def add_minus_if(self, val1, op, val2):
        def minus_if():
            if self.ops[op](self.acc, val2):
                self.acc = val1 - self.acc
        self.cmds.append(minus_if)

    def add_cmd(self, line):
        toks = line.split(' ')
        if len(toks) == 5:
            if toks[3] == '+':
                self.add_plus(int(toks[4]))
            else:
                self.add_minus(int(toks[2]))
        else:
            if toks[3] == '+':
                self.add_plus_if(int(toks[4]), toks[7], int(toks[8]))
            else:
                self.add_minus_if(int(toks[2]), toks[7], int(toks[8]))

    def run(self):
        for cmd in self.cmds:
            cmd()
        return self.acc

def main():
    computer = Computer()
    with open(sys.argv[1]) as f:
        for line in f:
            computer.add_cmd(line.rstrip())

    computer.acc = 2026
    computer.run()
    print('Part 1:', computer.acc)

main()
