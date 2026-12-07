import sys
import networkx as nx

def main():
    G = nx.Graph()
    with open(sys.argv[1]) as f:
        for line in f:
            source, dests = line.rstrip().split('-')
            source = int(source)
            for dest in dests.split(','):
                G.add_edge(source, int(dest))

    print('Part 1:', nx.centroid(G)[0])

main()
