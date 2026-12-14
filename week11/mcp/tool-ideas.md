# Tool ideas — finished early? Read-only, one shell command each

Pick one. Every idea wraps a command you have already typed this term, so
you can check the tool's answer by hand. Keep the pattern of the two tools
already in `server.py`: the decorator, a plain function name (the model
sees it), typed arguments if any, a one-line docstring that says what it
does (the model reads *only* this), a string returned.

| tool name | wraps | week | docstring, first draft |
|---|---|---|---|
| `disk_free()` | `df -hT` | 7 | Show free space per mounted filesystem. |
| `gpu_here()` | `nvidia-smi --query-gpu=name,memory.total --format=csv,noheader` | 11 (the lecture; `command not found` here is an answer) | Report whether this machine has an NVIDIA GPU. |
| `git_recent(n: int = 5)` | `git log --oneline -n N` | 2 | The last N commits of this repository, one line each. |
| `containers_running()` | `docker ps --format '{{.Names}} {{.Image}} {{.Status}}'` | 8 | List the containers running on this machine. |
| `bench_ratios()` | read `week07/results.csv` and return it | 7 | The week-7 filesystem benchmark results, as CSV text. |
| `where_am_i()` | `uname -r` + `findmnt -T .` | 7 | Kernel and the filesystem this folder lives on. |

`subprocess.run([...], capture_output=True, text=True, timeout=20)` is the
shape; return `r.stdout or r.stderr` so a failing command explains itself
(see `gpu_here` for the no-GPU case — a tool that says "no GPU" is doing
its job).

## Not yet

A tool that **writes, deletes, installs or talks to the network** is a tool
the agent can be talked into using by a file it reads (week 6). Read-only
first; anything more is a decision you make on purpose, in a reviewed PR,
and write down. And a tool that takes a **path** argument can be
pointed at `~/.ssh` — if you build one, restrict it to the repository and
say so in the docstring.
