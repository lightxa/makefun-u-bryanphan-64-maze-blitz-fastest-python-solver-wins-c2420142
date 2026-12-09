import os
import sys

# seen[] codes: 0 = open unvisited, 1 = reached from S, 2 = reached from E,
# 3 = wall. Built from the grid with one C-level translate.
_TAB = bytes.maketrans(b"#.SE", b"\x03\x00\x00\x00")


def solve_one(rows, R, C):
    W = C + 2
    wall = b"#" * W
    parts = [wall]
    ap = parts.append
    for row in rows:
        ap(b"#" + row + b"#")
    ap(wall)
    grid = b"".join(parts)
    s = grid.find(b"S")
    e = grid.find(b"E")
    seen = bytearray(grid.translate(_TAB))
    N = len(grid)
    dist = [0] * N
    qs = [s]
    qe = [e]
    hs = 0
    he = 0
    seen[s] = 1
    seen[e] = 2
    Ds = -1  # deepest S layer fully expanded
    De = -1  # deepest E layer fully expanded
    best = None
    while True:
        rs = len(qs) - hs
        re_ = len(qe) - he
        if rs == 0:
            if best is not None:
                if re_ == 0:
                    return best
                side = 1
            else:
                return -1
        elif re_ == 0:
            if best is not None:
                side = 0
            else:
                return -1
        elif rs <= re_:
            side = 0
        else:
            side = 1
        if side == 0:
            # Expand one S layer (depth Ds + 1); new nodes get depth Ds + 2.
            end = len(qs)
            nd = Ds + 2
            qap = qs.append
            while hs < end:
                u = qs[hs]
                hs += 1
                n = u - 1
                m = seen[n]
                if m == 0:
                    seen[n] = 1
                    dist[n] = nd
                    qap(n)
                elif m == 2:
                    c = nd + dist[n]
                    if best is None or c < best:
                        best = c
                n = u + 1
                m = seen[n]
                if m == 0:
                    seen[n] = 1
                    dist[n] = nd
                    qap(n)
                elif m == 2:
                    c = nd + dist[n]
                    if best is None or c < best:
                        best = c
                n = u - W
                m = seen[n]
                if m == 0:
                    seen[n] = 1
                    dist[n] = nd
                    qap(n)
                elif m == 2:
                    c = nd + dist[n]
                    if best is None or c < best:
                        best = c
                n = u + W
                m = seen[n]
                if m == 0:
                    seen[n] = 1
                    dist[n] = nd
                    qap(n)
                elif m == 2:
                    c = nd + dist[n]
                    if best is None or c < best:
                        best = c
            Ds += 1
            if best is not None and Ds + De + 2 >= best:
                return best
        else:
            # Expand one E layer (depth De + 1); new nodes get depth De + 2.
            end = len(qe)
            nd = De + 2
            qap = qe.append
            while he < end:
                u = qe[he]
                he += 1
                n = u - 1
                m = seen[n]
                if m == 0:
                    seen[n] = 2
                    dist[n] = nd
                    qap(n)
                elif m == 1:
                    c = nd + dist[n]
                    if best is None or c < best:
                        best = c
                n = u + 1
                m = seen[n]
                if m == 0:
                    seen[n] = 2
                    dist[n] = nd
                    qap(n)
                elif m == 1:
                    c = nd + dist[n]
                    if best is None or c < best:
                        best = c
                n = u - W
                m = seen[n]
                if m == 0:
                    seen[n] = 2
                    dist[n] = nd
                    qap(n)
                elif m == 1:
                    c = nd + dist[n]
                    if best is None or c < best:
                        best = c
                n = u + W
                m = seen[n]
                if m == 0:
                    seen[n] = 2
                    dist[n] = nd
                    qap(n)
                elif m == 1:
                    c = nd + dist[n]
                    if best is None or c < best:
                        best = c
            De += 1
            if best is not None and Ds + De + 2 >= best:
                return best


def main():
    if len(sys.argv) >= 3:
        inpath = sys.argv[1]
        outpath = sys.argv[2]
    else:
        name = os.listdir("/input")[0]
        inpath = "/input/" + name
        outpath = "/output/" + os.path.splitext(name)[0] + ".out"
        os.makedirs("/output", exist_ok=True)
    toks = open(inpath, "rb").read().split()
    t = int(toks[0])
    i = 1
    out = []
    ap = out.append
    for _ in range(t):
        R = int(toks[i])
        C = int(toks[i + 1])
        i += 2
        ap(str(solve_one(toks[i:i + R], R, C)))
        i += R
    open(outpath, "wb").write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()
