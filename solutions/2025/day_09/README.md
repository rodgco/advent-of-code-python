# Day 9 (2025)

`Movie Theater` ([prompt](https://adventofcode.com/2025/day/9))

Every tile is a unit square, so a rectangle between two red tiles `a` and `b`
covers `(|ax - bx| + 1) * (|ay - by| + 1)` tiles - both opposite corners are
part of it.

## Part 1

Brute force over all pairs of red tiles (496 of them, so ~123k rectangles).

Watch out for the area formula: `abs(ax - bx + 1)` is *not* the same as
`abs(ax - bx) + 1`. It silently loses a tile whenever a delta is negative, which
is what made part 2 come out too low - part 1 happened to find its maximum
between tiles with positive deltas, so it was unaffected.

## Part 2

The red tiles, connected in input order, are the boundary of the loop. Because
every boundary runs along a line of tile centers, no tile is ever cut in half: a
tile is red or green exactly when its center is on or inside the loop's polygon.
So the rectangle between two tiles is all red/green exactly when its whole box
is covered by that polygon - a `prepared` geometry plus `covers()` (not
`contains()`, which excludes boxes that touch the boundary).

Tiles inside the loop take no part in the test, which is why a ~123k rectangle
brute force over a 100k x 100k grid is fine.
