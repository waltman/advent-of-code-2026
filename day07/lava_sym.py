#!/usr/bin/env python
import sys

symbols = set()
cmds = []
with open(sys.argv[1]) as f:
    for line in f:
        toks = line.rstrip().split(' ')
        if toks[2] == 'at':
            symbols.add(toks[0])
            r,c = toks[-1].split(',')
            cmds.append(f'{toks[0]} = [{r} {c}];')
        elif toks[2] == 'between':
            symbols.add(toks[0])
            symbols.add(toks[3])
            symbols.add(toks[5])
            cmds.append(f'{toks[0]} = ({toks[3]} + {toks[5]}) ./ 2;')
        else:
            symbols.add(toks[0])
            symbols.add(toks[4])
            r,c = toks[2].split(',')
            cmds.append(f'{toks[0]} = [{r} {c}] + {toks[4]};')

sym_space = ' '.join(list(symbols))
print(f'syms {sym_space}')
for cmd in cmds:
    print(cmd)
print('SHOVEL')
