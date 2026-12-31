"""Enumerate path and cycle components of one radius on twelve labels.

The order of each component is its number of vertices. We omit isolated
vertices. Matchings at refined levels receive colors 0,1,2. Only induced
edge pairs can witness a remaining window in the original graph.
"""
from collections import Counter
from itertools import combinations

COMPONENTS = tuple((n, cycle) for n in range(2, 13) for cycle in range(1 + (n >= 3)))


def graphs(vertices=12, first=0):
    yield ()
    for index in range(first, len(COMPONENTS)):
        n, cycle = COMPONENTS[index]
        if n > vertices:
            break
        for rest in graphs(vertices - n, index):
            yield ((n, cycle),) + rest


def check(graph):
    start = 0
    edges = []
    for n, cycle in graph:
        for i in range(n - 1 + cycle):
            color = 2 if i == n - 1 and n % 2 else i % 2
            edges.append(({start + i, start + (i + 1) % n}, color))
        start += n
    degree = Counter(v for e, _ in edges for v in e)
    w = sum(value == 2 for value in degree.values())
    h = graph.count((3, 1))
    split = 0
    for (e, i), (f, j) in combinations(edges, 2):
        if e & f:
            assert i != j
            continue
        if i != j and sum(g <= e | f for g, _ in edges) == 2:
            split += 1
    assert split <= 4 * (w - 3*h) + 9*h
    return w, h, split


if __name__ == "__main__":
    maxima = Counter()
    histogram = Counter()
    for graph in graphs():
        w, h, split = check(graph)
        histogram[h] += 1
        maxima[w, h] = max(maxima[w, h], split)
    assert sum(histogram.values()) == 232
    print("Graph counts by number of triangles", sorted(histogram.items()))
    for h in range(5):
        print("triangles", h, "max split by number of degree-two vertices",
              [maxima.get((w, h)) for w in range(13)])
