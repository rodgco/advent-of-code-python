# Day 11 (2025)

`Reactor` ([prompt](https://adventofcode.com/2025/day/11))

The input is a directed graph of devices, so counting paths is memoised DFS over
the device names.

## Part 1

Count paths from `you` to `out`: number of paths at a device is the sum of the
paths of its outputs, computed once per device.

## Part 2

Same graph, but from `svr` to `out` and every path has to visit both `dac` and
`fft`. Instead of walking paths, walk the product of the graph and a 2-bit
"visited" mask, so the memo key is `(device, seen)` and a path only counts when
it ends at `out` with both bits set.

The counts get big (429 trillion paths), which Python's integers handle for free.
