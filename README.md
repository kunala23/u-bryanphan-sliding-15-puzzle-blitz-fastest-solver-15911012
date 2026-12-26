# Sliding 15-puzzle blitz: optimal solver

[![license](https://img.shields.io/github/license/kunala23/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)](https://github.com/kunala23/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/blob/main/LICENSE) [![last commit](https://img.shields.io/github/last-commit/kunala23/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)](https://github.com/kunala23/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/commits/main) [![repo size](https://img.shields.io/github/repo-size/kunala23/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)](https://github.com/kunala23/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)

Given a solvable 4x4 sliding 15-puzzle board, `main.py` outputs the
minimum number of single-tile slides to reach
`1 2 3 4 / 5 6 7 8 / 9 10 11 12 / 13 14 15 0`.

Method: A* over board states (16 tile bytes) with the admissible
Manhattan-distance + linear-conflict heuristic — Manhattan updated
incrementally per move, linear conflicts recomputed per state, and a
best-g table pruning revisits, so the first solved board popped is
optimal.

## Run / test

```sh
printf '2 3 7 4\n1 5 0 8\n9 6 10 12\n13 14 11 15\n' | python3 main.py  # -> 9
python3 test_solver.py
```

In the grader it reads the one `/input/<id>.in` file and writes
`/output/<id>.out`; with no `/input` file it reads stdin and prints.
Build-only entry: built and pushed, **not submitted** (transcript
bundle blocked). MIT; see `LICENSE`.
