#!/usr/bin/env python
import sys

def code_len(barcode):
    for plen in range(1, len(barcode)):
        pgm = barcode[:plen]
        pgms = []
        for j in range(plen, len(barcode), plen):
            pgms.append(barcode[j:j+plen])
        ok = True
        for i in range(plen):
            if pgm[i] == '?': # everything else at this position has to be a ? or only one other color
                colors = set()
                for p2 in pgms:
                    if i >= len(p2):
                        continue
                    if p2[i] != '?':
                        colors.add(p2[i])
                if len(colors) > 1:
                    ok = False
                    break
            else: # everything else at this position has to be this color or a ?
                for p2 in pgms:
                    if i >= len(p2):
                        continue
                    if p2[i] not in {'?', pgm[i]}:
                        ok = False
                        break
        if ok:
            return plen

    return len(barcode)
            

def main():
    part1 = 0
    barcode2 = ''

    with open(sys.argv[1]) as f:
        for line in f:
            barcode = line.rstrip()
            barcode2 += barcode
            part1 += code_len(barcode)

    print('Part 1:', part1)
    print('Part 2:', code_len(barcode2))
                        
main()
