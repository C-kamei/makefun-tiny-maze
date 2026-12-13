# Tiny Maze

[![make.fun](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/C-kamei/makefun-tiny-maze/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/C-kamei/makefun-tiny-maze/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

Shortest-path maze solver for the make.fun Tiny Maze bounty: the fewest Python bytes wins.
It reads mazes from /input/<id>.in and writes step counts to /output/<id>.out.
A breadth-first search over the rows joined into one string, with a visited-distance dict.
Checked against the kit's public examples (ex1-brief, ex2-edges, p1-practice) and 300 random fuzz mazes.
Edge cases covered: 1-row and 1-column mazes, S and E adjacent, walled-off exits.
Entry: main.py, 607 bytes.
