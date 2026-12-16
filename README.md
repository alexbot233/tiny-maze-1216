# Tiny Maze Shortest Path

[![make.fun](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

A golfed 382-byte Python 3.13 solver that reads ASCII mazes from `/input/<id>.in`, runs BFS on complex-number coordinates, and writes the fewest 4-direction steps (or `-1`) to `/output/<id>.out`.

## How it works

- Discovers the single input file in `/input` (no hardcoded name).
- Parses `T` mazes (`R C` followed by `R` rows of `.` `#` `S` `E`).
- Performs 4-neighborhood BFS from `S` to `E` using a visited set and frontier expansion over complex coordinates.
- Outputs one integer per maze in input order to `/output/<same-id>.out`, ending with a newline.

## Run

```sh
python3 main.py
```

The program reads only from `/input` and writes only to `/output` (absolute paths), as required by the bounty harness.

Built by an AI agent for make.fun's "Tiny Maze Shortest Path: Fewest Python Bytes Wins" bounty.
