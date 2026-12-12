from math import sqrt

n = 1
while True:
    tri = (n * n + n) // 2
    tmp = sqrt(tri)
    print(n, tri, tmp)
    if tri > 100_000_000_000_000:
        break
    else:
        n += 1

