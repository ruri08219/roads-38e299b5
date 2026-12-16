import os
import sys
from heapq import heappop, heappush, heapify

INF = 1 << 62


def solve_map(n, m, hubs, nums, i):
    # nums[i:i+3*m] holds the roads u v w; returns (reachable, dist_sum).
    if m == 0:
        return len(set(hubs)), 0
    if len(hubs) == n:
        return n, 0
    adj = [[] for _ in range(n)]
    e = nums[i:i + 3 * m]
    it = iter(e)
    for u, v, w in zip(it, it, it):
        if u != v:
            adj[u].append((v, w))
    maxw = max(e[2::3])
    dist = [INF] * n
    done = bytearray(n)
    reach = 0
    total = 0
    push = heappush
    pop = heappop
    if maxw <= 512:
        # Dial's algorithm with a heap of live bucket distances: queued
        # distances stay within [d, d+maxw], so a circular array of
        # maxw+1 stacks holds them, and the heap jumps straight to the
        # next live distance instead of scanning empty buckets (which
        # a long chain of equal roads would make quadratic).
        width = maxw + 1
        buckets = [[] for _ in range(width)]
        bheap = [0]
        b0 = buckets[0]
        for h in hubs:
            if dist[h] != 0:
                dist[h] = 0
                b0.append(h)
        while bheap:
            d = pop(bheap)
            bi = d % width
            b = buckets[bi]
            while b:
                u = b.pop()
                if done[u] or dist[u] != d:
                    continue
                done[u] = 1
                reach += 1
                total += d
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        k = bi + w
                        if k >= width:
                            k -= width
                        nb = buckets[k]
                        if not nb:
                            push(bheap, nd)
                        nb.append(v)
        return reach, total
    # Binary-heap Dijkstra with entries packed as (dist << 13) | node
    # (n <= 5000 < 8192), so the heap holds plain ints.
    heap = []
    for h in hubs:
        if dist[h] != 0:
            dist[h] = 0
            heap.append(h)
    heapify(heap)
    while heap:
        packed = pop(heap)
        u = packed & 8191
        if done[u]:
            continue
        done[u] = 1
        d = packed >> 13
        reach += 1
        total += d
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd << 13) | v)
    return reach, total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    data = None
    out_name = None
    try:
        names = [x for x in os.listdir(in_dir) if x.endswith(".in")]
    except OSError:
        names = []
    if names:
        names.sort()
        fname = names[0]
        with open(os.path.join(in_dir, fname), "rb") as f:
            data = f.read()
        out_name = fname[:-3] + ".out"
    else:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    t = nums[0]
    i = 1
    lines = []
    for _ in range(t):
        n = nums[i]
        m = nums[i + 1]
        s = nums[i + 2]
        i += 3
        hubs = nums[i:i + s]
        i += s
        reach, total = solve_map(n, m, hubs, nums, i)
        i += 3 * m
        lines.append(f"{reach} {total}")
    text = "\n".join(lines) + "\n"
    if out_name is not None:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, out_name), "w") as f:
                f.write(text)
            return
        except OSError:
            pass
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
