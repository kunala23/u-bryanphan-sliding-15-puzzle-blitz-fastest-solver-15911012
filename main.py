"""Optimal 15-puzzle solver: minimum single-tile slides to solved.

Input (grader): the one /input/<id>.in file, 4 lines of 4 space-separated
integers 0..15 (0 = blank), a solvable board. Output: /output/<id>.out
holding the minimum move count and one LF. With no /input file it reads
the board from stdin and prints the answer (the public sample mode).

Method: A* over board states (bytes of 16 tiles) with the admissible
Manhattan-distance + linear-conflict heuristic. Manhattan is updated
incrementally per move; linear conflicts are recomputed from the tile
rows/columns. A best-g table prunes revisits, so the first time the
solved board is popped its g is the optimum.
"""

import heapq
import os
import sys

GOAL = bytes(range(1, 16)) + b"\x00"
# MD[tile][pos]: Manhattan distance from pos to tile's goal cell.
MD = [[0] * 16 for _ in range(16)]
for tile in range(1, 16):
    gr, gc = divmod(tile - 1, 4)
    for pos in range(16):
        r, c = divmod(pos, 4)
        MD[tile][pos] = abs(r - gr) + abs(c - gc)
# NEIGHBORS[blank]: cells a tile can slide from into the blank.
NEIGHBORS = []
for pos in range(16):
    r, c = divmod(pos, 4)
    cells = []
    if r > 0:
        cells.append(pos - 4)
    if r < 3:
        cells.append(pos + 4)
    if c > 0:
        cells.append(pos - 1)
    if c < 3:
        cells.append(pos + 1)
    NEIGHBORS.append(tuple(cells))


def linear_conflict(state: bytes) -> int:
    extra = 0
    # Row conflicts: tiles in their goal row, goal columns out of order.
    for r in range(4):
        cols = []
        base = r * 4
        for c in range(4):
            tile = state[base + c]
            if tile and (tile - 1) // 4 == r:
                cols.append((tile - 1) % 4)
        for i in range(len(cols)):
            ci = cols[i]
            for j in range(i + 1, len(cols)):
                if ci > cols[j]:
                    extra += 2
    # Column conflicts: symmetric.
    for c in range(4):
        rows = []
        for r in range(4):
            tile = state[r * 4 + c]
            if tile and (tile - 1) % 4 == c:
                rows.append((tile - 1) // 4)
        for i in range(len(rows)):
            ri = rows[i]
            for j in range(i + 1, len(rows)):
                if ri > rows[j]:
                    extra += 2
    return extra


def solve(board) -> int:
    start = bytes(board)
    if start == GOAL:
        return 0
    blank = start.index(0)
    manhattan = sum(MD[tile][pos] for pos, tile in enumerate(start) if tile)
    h0 = manhattan + linear_conflict(start)
    # Heap entries: (f, g, state, blank, manhattan)
    heap = [(h0, 0, start, blank, manhattan)]
    best = {start: 0}
    push = heapq.heappush
    pop = heapq.heappop
    while heap:
        _f, g, state, blank, manh = pop(heap)
        if g > best.get(state, -1):
            continue
        if state == GOAL:
            return g
        ng = g + 1
        for cell in NEIGHBORS[blank]:
            tile = state[cell]
            buf = bytearray(state)
            buf[blank] = tile
            buf[cell] = 0
            nxt = bytes(buf)
            if best.get(nxt, 1 << 30) <= ng:
                continue
            best[nxt] = ng
            nmanh = manh + MD[tile][blank] - MD[tile][cell]
            push(heap, (ng + nmanh + linear_conflict(nxt), ng, nxt, cell, nmanh))
    raise ValueError("unsolvable board")


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
        if names:
            name = sorted(names)[0]
    if name is not None:
        with open(os.path.join(in_dir, name), encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()
    board = [int(x) for x in text.split()][:16]
    answer = str(solve(board)) + "\n"
    if name is not None:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w", encoding="utf-8", newline="\n") as f:
            f.write(answer)
    sys.stdout.write(answer)


if __name__ == "__main__":
    main()
