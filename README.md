# roads-38e299b5

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/ruri08219/roads-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/ruri08219/roads-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Shortest routes from dispatch hubs across up to 32 weighted directed road
networks, in pure Python (standard library only). The program reads the maps
from `/input/<id>.in` and writes one line per map to `/output/<id>.out`: how
many nodes are reachable from the nearest hub, and the sum of their shortest
distances.

How it solves each map:

- Every integer of the test is parsed at once with
  `list(map(int, data.split()))`, then each map's roads are grouped by their
  start node in a single pass (self-loops dropped: with non-negative lengths
  they can never shorten a route). A map with no roads, or with every node a
  hub, is answered without building anything.
- All hubs start together in one multi-source Dijkstra, so each road is
  relaxed once instead of once per hub. A node is counted and its distance
  added to the sum at the moment it settles, so there is no final scan.
- When a map's longest road is at most 512, Dial's algorithm runs instead:
  queued distances always lie within a window of that length, so a circular
  array of stacks holds them, and a small heap of live bucket distances jumps
  straight to the next distance that has work — no scanning of empty
  buckets, which a long chain of equal roads would make quadratic. This is
  the fast path for the zero-length and small-length maps.
- Longer roads use a binary heap whose entries are packed into one integer,
  `(distance << 13) | node` (at most 5,000 nodes), so the heap holds plain
  ints and a settled-node bytearray discards outdated entries in one check.

Validation: the solver was checked on 600 generated maps (zero-length and
small-length roads, unreachable parts, every node a hub, no roads at all,
self-loops, parallel roads, dense maps, chains with shortcuts, grids and
long roads whose distances pass 2^32 and whose sums pass 10^13) against an
independent Dijkstra, with zero mismatches, and it reproduces all three
public examples of the kit byte for byte. On this machine a synthetic
largest-map test (5,000 nodes, 25,000 roads, 10 hubs, plus a second map
nearly as large) runs in about 0.16 s in-process and the kit's practice
test in about 0.13 s, inside the 0.75 s per-test cap.

## Run it

```sh
python3 -P -s main.py
```

(with the maps mounted at `/input/<id>.in`; `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR` are honoured for local grading)

---

<sub>Entered on [make.fun](https://make.fun/?ref=e2sxs7f4&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
