# Task: Tiny Maze Shortest Path (make.fun bounty, fewest Python bytes wins)

Write `main.py` at the repo root. Python 3.13 only, standard library only.

## What it must do
- Read the ONLY file in `/input` (its name is an id like `ex1-brief.in`; discover it with `os.listdir('/input')` — do not hardcode a name).
- Input format: first line is integer T (1..100). Then T mazes. Each maze: a line `R C`, then R rows of exactly C characters. `.` open, `#` wall, `S` start, `E` exit. Exactly one S and one E per maze.
- For each maze compute the FEWEST 4-direction steps (up/down/left/right, in-grid, not onto `#`) from S to E, or `-1` if unreachable. Do NOT count cells on the path — count steps. No diagonal steps, no wrapping around grid edges, no moving from end of one row to start of the next.
- Write T lines (one integer per maze, input order) to `/output/<same-id>.out` (e.g. `/output/ex1-brief.out`). End the last line with `\n`.
- stdin is closed and stdout ignored during grading. Never write any file inside the repo or read a relative path — only `/input` and `/output` absolute paths.

## Bounds & performance (must pass)
- R,C <= 100, at most 100,000 cells per file. Time cap 4 seconds wall per test. Use BFS with a proper visited set / deque — NOT a naive "expand whole frontier each round over all cells" scan and NOT a queue with duplicate cells. One CPU, 1024 MB.

## Verify locally before finishing
- Example: with input file content `2\n3 4\nS..#\n.#..\n..#E\n2 3\nS#E\n.#.\n` the output must be `5\n-1\n`.
- Test by copying the kit examples: for each file in /root/makefun/tiny-maze-1216/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d-kit/examples/input/, place it in a scratch dir as the only file, run `python3 main.py` with env MAKEFUN_INPUT_DIR/MAKEFUN_OUTPUT_DIR unset is fine (hardcode /input, /output; create /input and /output with mkdir -p /input /output only if they don't exist — on this dev machine you may create those dirs and clean them after; in grading they already exist and /output is writable). Compare against the matching file in .../examples/reference/.
- Also confirm `env -i python3 main.py` (repo as cwd) exits 0.

## Goal after it is correct
This is a code-golf competition: smallest total size wins. Keep the code CORRECT first, then make it as few bytes as possible while still fast (BFS with deque + visited set) and still readable enough to be your own work.
