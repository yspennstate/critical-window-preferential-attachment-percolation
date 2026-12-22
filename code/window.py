"""Largest components of percolated preferential attachment graphs.

Model (d): m parallel edges between vertices 1 and 2, then every new vertex sends m edges,
one after the other, to earlier vertices with probability proportional to degree + delta.
Two retentions are used on the same graphs: p_c, and the p with L(p) = log n.
Usage: python window.py [graphs per size]
"""
import math, random, sys

m, delta = 2, 8.0
D = 2*m + delta
eta = delta/(2*D)
A, B, C = m*(m+delta)/D, m*(m+1+delta)/D, (m-1)*(m+delta)/D
S = math.sqrt(B*C)
pc = eta/(A+S)

def width(p):
    d = eta - p*A
    k = math.sqrt((p*S)**2 - d*d)
    return (math.pi - math.atan2(k, d))/k

def retention(L):
    lo, hi = pc*(1+1e-12), 0.9
    for _ in range(200):
        mid = (lo+hi)/2
        if width(mid) > L: lo = mid
        else: hi = mid
    return (lo+hi)/2

def graph(n, rng):
    ends = [0, 1]*m            # endpoints of all edges, for degree-biased choice
    for v in range(2, n):
        for _ in range(m):
            own = sum(1 for e in ends[-2*m:] if e == v)
            old = len(ends) - own
            while True:
                if rng.random()*(old + delta*v) < old:
                    u = ends[int(rng.random()*len(ends))]
                    if u == v: continue
                else:
                    u = int(rng.random()*v)
                break
            ends.append(v); ends.append(u)
    return ends

def components(n, ends, marks, p):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for i, q in enumerate(marks):
        if q < p:
            a, b = find(ends[2*i]), find(ends[2*i+1])
            if a != b: parent[max(a, b)] = min(a, b)
    size = {}
    for x in range(n):
        r = find(x); size[r] = size.get(r, 0) + 1
    return sorted(size.values(), reverse=True)[:3]

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    print('m=%d delta=%g p_c=%.6f graphs per size %d' % (m, delta, pc, N))
    print('columns: n, p, mean of C1/sqrt n, C2/sqrt n, C3/sqrt n, standard error for C1, C1*log n/sqrt n')
    for e in range(10, 15):
        n = 2**e; rng = random.Random(1000+e); ps = [pc, retention(math.log(n))]
        rows = [[], []]
        for _ in range(N):
            ends = graph(n, rng); marks = [rng.random() for _ in range(len(ends)//2)]
            for j, p in enumerate(ps): rows[j].append(components(n, ends, marks, p))
        for j, p in enumerate(ps):
            mean = [sum(r[i] for r in rows[j])/N/math.sqrt(n) for i in range(3)]
            sd = math.sqrt(sum((r[0]/math.sqrt(n)-mean[0])**2 for r in rows[j])/(N-1)/N)
            print('%7d %.5f  %.3f %.3f %.3f  %.3f  %.2f' % (n, p, *mean, sd, mean[0]*math.log(n)), flush=True)
