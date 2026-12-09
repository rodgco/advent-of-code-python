# CHANGELOG

_released `2026-12-08`_

- **2025 Day 9**: Completed both parts
  - Fixed `area()` dropping a tile for pairs with a negative delta
    (`abs(a - b + 1)` -> `abs(a - b) + 1`), which made part 2 answer too low
  - Part 2 now tests containment with a prepared geometry and `covers()`,
    cutting the run from 8.4s to 0.7s
- **2025 Day 10**: Completed both parts (BFS over light states, then an ILP for
  the joltage counters)
- **2025 Day 11**: Completed both parts (memoised path counts, then a DP over
  `(device, visited)` states)
- **2025 Day 12**: Completed (part 2 is story only)
- **2025 Days 3-8**: Backfilled their "completed both parts" entries
- **2024 Day 2**: Completed both parts (the previous attempt called a function
  that never existed)

- **Lint and types**: `ruff check`, `ruff format` and `pyright` are clean now
  - **`solutions/base.py`**: `fun()` takes `self`, `InputType` includes
    `list[list[str]]`, the `INTSPLIT2COL` and `STRMATCH` parsing return proper
    types, and `STRMATCH` raises when a line doesn't match the pattern
  - **`pyproject.toml`**: point `pyright` at the uv-managed `.venv`, which it
    was not finding on its own
  - **Solutions**: `fun()` overrides all take `text`, and the regex/`milp`
    call sites handle their optional and array-typed arguments properly

- **Performance**:
  - **2025 Day 2**: generate the ~100k repeated-digit ids instead of scanning
    all 2.6M ids in the ranges (9.2s -> 0.2s)
  - **2025 Day 4**: look up roll locations in a set rather than a list while
    building the adjacency map (41.5s -> 0.03s)
  - **2025 Day 8**: sort the junction box pairs by distance once and sweep them
    with a union-find instead of rescanning every circuit per pair
    (210s -> 0.07s)

- **Dependencies**: refreshed the lockfile, added `matplotlib` and `shapely`
- **`.gitignore`**: ignore local `mise.toml`, which holds the AoC session token

_released `2025-12-02`_

- **2025 Day 2**: Completed both parts
- **2024 Day 2**: Work in progress

- **arr_utils.py**: Added `all_equal()` function to check if all elements in an array are equal
- **text_utils.py**: Added text manipulation utilities:
  - `split_into_chunks()`: Split text into a specified number of chunks
  - `split_into_chunks_bysize()`: Split text into chunks of a specific size

_released `2025-12-02`_

- **2025 Day 1**: Completed both parts

_released `2025-11-30`_

- **2024 Day 1**: Completed both parts
