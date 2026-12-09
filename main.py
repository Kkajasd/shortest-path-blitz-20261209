import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def main():
    # Case id: argv[1] when given, else the single .in file under /input.
    if len(sys.argv) > 1:
        in_path = sys.argv[1]
        case = os.path.splitext(os.path.basename(in_path))[0]
    else:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
        case = names[0][:-3]
        in_path = "/input/" + names[0]
    out_path = "/output/" + case + ".out"

    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]; v = nums[idx + 1]; w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source, dedupe targets per source.
    by_src = {}
    for qi in range(q):
        s = nums[idx]; t = nums[idx + 1]
        idx += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    heappush_local = heappush
    heappop_local = heappop

    for s, targets in by_src.items():
        # s == t answers are 0 without any search.
        remaining = 0
        for t, qidxs in targets.items():
            if t == s:
                for qi in qidxs:
                    ans[qi] = 0
            else:
                remaining += 1
        if remaining == 0:
            continue

        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        settled = targets  # target -> [query indices]
        settled.pop(s, None)  # s==t already answered; a 0-cycle must not re-settle it
        while heap:
            du, u = heappop_local(heap)
            if du != dist[u]:
                continue
            lst = settled.get(u)
            if lst is not None:
                for qi in lst:
                    ans[qi] = du
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush_local(heap, (nd, v))

    with open(out_path, "wb") as f:
        f.write("\n".join(map(str, ans)).encode() + b"\n")


if __name__ == "__main__":
    main()
