# Day 10 (2025)

`Factory` ([prompt](https://adventofcode.com/2025/day/10))

Each line is one machine: an indicator light diagram, the buttons, and the
joltage requirements.

## Part 1

Pressing a button twice cancels out, so only whether each button is pressed an
odd number of times matters - and any solution that presses a button twice can
be shortened. The fewest presses is therefore the shortest path over light
states, where a button is a toggle mask.

Machines have at most 10 lights, so a plain BFS over the `2^10` states (buttons
are the edges) is instant, and the answer is 578 over 193 machines.

## Part 2

Now each button increments every counter it lists, so this is:

    minimise  sum(x)
    subject to  A x = joltages,  x >= 0,  x integer

with `A[i][button] = 1` when the button touches counter `i`. That's an integer
program, and `scipy.optimize.milp` (HiGHS) solves each of the 193 machines in a
few milliseconds.

Splitting the linear (part 1) and integer (part 2) cases is the whole trick
here - part 1 is GF(2) and part 2 is ILP, and neither approach handles both.
