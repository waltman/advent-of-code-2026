#!/usr/bin/env python
import sys
from operator import lt, gt

class Computer:
    def __init__(self):
        self.acc = 0
        self.cmds = []
        self.inv_cmds = []
        self.ops = {
            '<': lt,
            '>': gt,
        }

    def add_plus(self, val):
        def plus():
            self.acc += val
        self.cmds.append(plus)

    def add_inv_plus(self, val):
        def inv_plus(acc):
            yield acc - val
        self.inv_cmds.append(inv_plus)

    def add_minus(self, val):
        def minus():
            self.acc = val - self.acc
        self.cmds.append(minus)

    def add_inv_minus(self, val):
        def inv_minus(acc):
            yield val - acc
        self.inv_cmds.append(inv_minus)

    def add_plus_if(self, val1, op, val2):
        def plus_if():
            if self.ops[op](self.acc, val2):
                self.acc += val1
        self.cmds.append(plus_if)

    def add_inv_plus_if(self, val1):
        def inv_plus_if(acc):
            yield acc - val1
            yield acc
        self.inv_cmds.append(inv_plus_if)

    def add_minus_if(self, val1, op, val2):
        def minus_if():
            if self.ops[op](self.acc, val2):
                self.acc = val1 - self.acc
        self.cmds.append(minus_if)

    def add_inv_minus_if(self, val1):
        def inv_minus_if(acc):
            yield val1 - acc
            yield acc
        self.inv_cmds.append(inv_minus_if)

    def add_cmd(self, line):
        toks = line.split(' ')
        if len(toks) == 5:
            if toks[3] == '+':
                self.add_plus(int(toks[4]))
                self.add_inv_plus(int(toks[4]))
            else:
                self.add_minus(int(toks[2]))
                self.add_inv_minus(int(toks[2]))
        else:
            if toks[3] == '+':
                self.add_plus_if(int(toks[4]), toks[7], int(toks[8]))
                self.add_inv_plus_if(int(toks[4]))
            else:
                self.add_minus_if(int(toks[2]), toks[7], int(toks[8]))
                self.add_inv_minus_if(int(toks[2]))

    def run(self, acc):
        self.acc = acc
        for cmd in self.cmds:
            cmd()
        return self.acc

    def run_inv(self, target):
        pi_vals = set()
        stack = [(target, len(self.inv_cmds)-1)]
#        seen = set()
        while stack:
            acc, idx = stack.pop()
            # if (acc, idx) in seen:
            #     continue
 #           seen.add((acc, idx))
#            print(f'popped {acc=} {idx=} {stack=}')
            if idx == -1:
                if self.run(acc) == target:
                    pi_vals.add(acc)
                    print(len(pi_vals), len(stack))
            else:
                for result in self.inv_cmds[idx](acc):
                    stack.append((result, idx-1))

        return pi_vals

def main():
    computer = Computer()
    with open(sys.argv[1]) as f:
        for line in f:
            computer.add_cmd(line.rstrip())

    computer.run(2026)
    print('Part 1:', computer.acc)

    pi_vals = computer.run_inv(2026)
#    pi_vals = computer.run_inv(3545)
    print(sorted(list(pi_vals)))
    print('Part 2:', len(pi_vals))

main()
