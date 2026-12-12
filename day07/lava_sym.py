#!/usr/bin/env python
# This code writes a python script that uses sympy to solve the problem.

import sys
from sympy import symbols, Eq, solve

print('from sympy import symbols, Eq, solve')

syms = set()
equations = []
with open(sys.argv[1]) as f:
    lines = [line.rstrip() for line in f]
    
for line in lines:
    toks = line.split(' ')
    if toks[2] == 'at':
        syms.add(toks[0] + '_x')
        syms.add(toks[0] + '_y')
    elif toks[2] == 'between':
        syms.add(toks[0] + '_x')
        syms.add(toks[0] + '_y')
        syms.add(toks[3] + '_x')
        syms.add(toks[3] + '_y')
        syms.add(toks[5] + '_x')
        syms.add(toks[5] + '_y')
    else:
        syms.add(toks[0] + '_x')
        syms.add(toks[0] + '_y')
        syms.add(toks[4] + '_x')
        syms.add(toks[4] + '_y')

sym_comma = ','.join(sorted(list(syms)))
sym_space = ' '.join(sorted(list(syms)))
print(f'{sym_comma} = symbols("{sym_space}")')
print(f'syms = [{sym_comma}]')

print('eqns = []')
for line in lines:
    toks = line.split(' ')
    if toks[2] == 'at':
        x,y = toks[-1].split(',')
        print(f'eqns.append(Eq({toks[0]}_x, {x}))')
        print(f'eqns.append(Eq({toks[0]}_y, {y}))')
    elif toks[2] == 'between':
        print(f'eqns.append(Eq(2 * {toks[0]}_x - {toks[3]}_x, {toks[5]}_x))')
        print(f'eqns.append(Eq(2 * {toks[0]}_y - {toks[3]}_y, {toks[5]}_y))')
    else:
        x,y = toks[2].split(',')
        print(f'eqns.append(Eq({toks[0]}_x, {toks[4]}_x + {x}))')
        print(f'eqns.append(Eq({toks[0]}_y, {toks[4]}_y + {y}))')

print(f'result = solve(eqns, syms, dict=True)')

print('print("Part 1:", result[0][SHOVEL_x], result[0][SHOVEL_y])')
print('print("Part 2:", result[0][X_x], result[0][X_y])')

