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

    sp = dict(nx.all_pairs_shortest_path(G))
    best = 1e300
    for node in G.nodes:
        longest = max([len(path) for path in sp[node].values()])
        if longest < best:
            best = longest
            best_node = node

    print('Part 1:', best_node)

main()
