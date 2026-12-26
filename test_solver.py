"""Tests: solved board, public sample, one-move, and seeded scrambles
whose optimum is bounded by the scramble length (and checked for
parity of moves: optimum has the same parity as any solution path)."""

import random
import time

from main import solve

assert solve(list(range(1, 16)) + [0]) == 0
sample = [2, 3, 7, 4, 1, 5, 0, 8, 9, 6, 10, 12, 13, 14, 11, 15]
assert solve(sample) == 9, solve(sample)
one = list(range(1, 16)) + [0]
one[14], one[15] = one[15], one[14]
assert solve(one) == 1

for steps, seed in [(20, 1), (30, 2), (40, 3)]:
    rng = random.Random(seed)
    board = list(range(1, 16)) + [0]
    blank, prev = 15, -1
    for _ in range(steps):
        r, c = divmod(blank, 4)
        options = []
        if r > 0:
            options.append(blank - 4)
        if r < 3:
            options.append(blank + 4)
        if c > 0:
            options.append(blank - 1)
        if c < 3:
            options.append(blank + 1)
        options = [o for o in options if o != prev]
        cell = rng.choice(options)
        board[blank], board[cell] = board[cell], board[blank]
        prev, blank = blank, cell
    t0 = time.time()
    optimum = solve(board)
    elapsed = time.time() - t0
    assert optimum <= steps and (steps - optimum) % 2 == 0, (steps, optimum)
    print(f"scramble={steps} seed={seed} optimum={optimum} time={elapsed:.3f}s")

print("all tests passed")
