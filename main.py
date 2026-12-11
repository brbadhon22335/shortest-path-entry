from heapq import heappop, heappush
import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n, m, q = nums[0], nums[1], nums[2]
    ans = ["-1"] * q
    base = 3 + 3 * m
    if m == 0:
        for i in range(q):
            j = base + 2 * i
            if nums[j] == nums[j + 1]:
                ans[i] = "0"
        return ("\n".join(ans) + "\n").encode() if q else b""

    ws = nums[5:base:3]
    dial = m >= 2 * n and max(ws) <= 64
    adj = [[] for _ in range(n)]
    for u, v, w in zip(nums[3:base:3], nums[4:base:3], ws):
        adj[u].append((v, w))
    del ws

    groups = {}
    for i in range(q):
        j = base + 2 * i
        s = nums[j]
        g = groups.get(s)
        if g is None:
            groups[s] = [(nums[j + 1], i)]
        else:
            g.append((nums[j + 1], i))
    del nums

    inf = 1 << 62
    fresh = len(groups) * n <= 3000000
    dist = None if fresh else [inf] * n
    is_target = None if fresh else bytearray(n)
    shift = max(1, (n - 1).bit_length())
    mask = (1 << shift) - 1
    push = heappush
    pop = heappop

    for s, g in groups.items():
        if fresh:
            dist = [inf] * n
            is_target = bytearray(n)
        targets = []
        for t, i in g:
            if t == s:
                ans[i] = "0"
            elif not is_target[t]:
                is_target[t] = 1
                targets.append(t)

        if targets and adj[s]:
            remaining = len(targets)
            dist[s] = 0
            heap = [s]
            if dial:
                touched = [s]
                settled = bytearray(n)
                buckets = {0: [s]}
                bheap = [0]
                while bheap and remaining:
                    d = pop(bheap)
                    bucket = buckets[d]
                    idx = 0
                    while idx < len(bucket):
                        u = bucket[idx]
                        idx += 1
                        if settled[u] or dist[u] != d:
                            continue
                        settled[u] = 1
                        if is_target[u]:
                            remaining -= 1
                            if remaining == 0:
                                break
                        for v, w in adj[u]:
                            nd = d + w
                            dv = dist[v]
                            if nd < dv:
                                if dv == inf:
                                    touched.append(v)
                                dist[v] = nd
                                b = buckets.get(nd)
                                if b is None:
                                    buckets[nd] = [v]
                                    push(bheap, nd)
                                else:
                                    b.append(v)
                    del buckets[d]
            elif fresh:
                while heap:
                    k = pop(heap)
                    u = k & mask
                    d = k >> shift
                    if d != dist[u]:
                        continue
                    if is_target[u]:
                        remaining -= 1
                        if remaining == 0:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        if nd < dist[v]:
                            dist[v] = nd
                            push(heap, (nd << shift) | v)
            else:
                touched = [s]
                while heap:
                    k = pop(heap)
                    u = k & mask
                    d = k >> shift
                    if d != dist[u]:
                        continue
                    if is_target[u]:
                        remaining -= 1
                        if remaining == 0:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        dv = dist[v]
                        if nd < dv:
                            if dv == inf:
                                touched.append(v)
                            dist[v] = nd
                            push(heap, (nd << shift) | v)
            for t, i in g:
                if t != s:
                    dv = dist[t]
                    if dv != inf:
                        ans[i] = str(dv)
            if not fresh:
                for v in touched:
                    dist[v] = inf

        if not fresh:
            for t in targets:
                is_target[t] = 0

    return ("\n".join(ans) + "\n").encode() if q else b""


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        out = solve(data)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open("/output/" + out_name, "wb") as f:
            f.write(out)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
