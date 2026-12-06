import sys

print("graph G {")
print('1 [label="1\\n(47,30)"]')
print('2 [label="2\\n(29,59)"]')
print('3 [label="3\\n(56,35)"]')
print('2026 [label="2026\\n?,?"]')
print("node [shape = doublecircle] 1 2 3 2026;")
print("node [shape = circle];")
with open(sys.argv[1]) as f:
    for line in f:
        source, dests = line.rstrip().split('-')
        for dest in dests.split(','):
            print(f'{source} -- {dest};')
    print("}")
    
