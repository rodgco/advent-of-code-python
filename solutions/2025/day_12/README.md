# Day 12 (2025)

`Christmas Tree Farm` ([prompt](https://adventofcode.com/2025/day/12))

Six present shapes (all 5-7 cells inside a 3x3 box), and 1000 regions of roughly
35x35 to 50x50, each asking for up to ~390 presents.

## Part 1

Packing is NP-hard, so the cheap test comes first: if the presents' total area
doesn't fit in the region, it can't work. Only 569 of the 1000 regions pass.

For the regions that do pass, "does it pack" is decided for real with a 0/1
program (one binary per shape/orientation/position, one "no cell used twice"
constraint per cell, one "place exactly this many of shape _i_" constraint per
shape), solved by `scipy.optimize.milp`.

The catch: no region here holds fewer than a dozen presents - they're packed
with hundreds - so a search over them would never finish. But that's fine,
because the regions are so tight (3 free tiles at most) that total area being
enough is what actually decides them, so the solver is only needed for small
regions like the example's. The example is what makes this visible: its third
region has 11 free tiles and the area check says yes, but it genuinely cannot
be packed (so it needs the ILP).

## Part 2

There is no second part - the story just ends. One star for the day.
