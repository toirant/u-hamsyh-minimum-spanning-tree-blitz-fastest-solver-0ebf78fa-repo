#!/usr/bin/env python3
"""Minimum spanning tree solver (Kruskal + union-find).

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree, or -1 when the graph is not connected.

Grading channels (per the bounty rules): the graph comes from
/input/<id>.in (the only file in /input) and the answer goes to
/output/<id>.out. The harness also publishes those mounts through the
environment (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR), which is how the
kit's local process driver exposes them; the mounts' own paths are used
when the variables are set, and /input and /output otherwise. When there
is no input directory at all (local runs, examples), the program reads
stdin and prints the answer to stdout instead.

Input format: first line "n m", then m lines "u v w" with 0-based
vertices and 0 <= w < 2**62. The answer can exceed 2**63, so all
arithmetic stays in Python's exact integers.
"""

import os
import sys


def solve_from_bytes(data):
    """Return the MST total weight for one graph given as raw bytes."""
    nums = list(map(int, data.split()))
    if not nums:
        return -1
    n = nums[0]
    m = nums[1]
    if n <= 1:
        return 0
    if m == 0:
        return -1

    # Build (weight, u, v) triples; the sort key is the weight first.
    edges = [
        (nums[i + 2], nums[i], nums[i + 1])
        for i in range(2, 2 + 3 * m, 3)
    ]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    par = parent  # local binding: the hot loop touches these constantly
    sz = size
    total = 0
    taken = 0
    need = n - 1

    for w, u, v in edges:
        # Find with path halving, inlined for speed.
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru == rv:
            continue  # loop, or an edge inside one component: skip it
        # Union by size: attach the smaller tree under the larger.
        if sz[ru] < sz[rv]:
            par[ru] = rv
            sz[rv] += sz[ru]
        else:
            par[rv] = ru
            sz[ru] += sz[rv]
        total += w
        taken += 1
        if taken == need:
            break

    return total if taken == need else -1


def find_case_dirs():
    """Return (input_dir, output_dir) for the graded case, or (None, None)."""
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = os.listdir(in_dir)
    except OSError:
        return None, None
    ins = [name for name in names if name.endswith(".in")]
    if not ins:
        return None, None
    return in_dir, out_dir


def main():
    in_dir, out_dir = find_case_dirs()
    if in_dir is not None:
        name = sorted(
            name for name in os.listdir(in_dir) if name.endswith(".in")
        )[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        answer = solve_from_bytes(data)
        # The output mount is provided by the grader; never remove it,
        # just write the answer file inside it.
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(str(answer) + "\n")
    else:
        answer = solve_from_bytes(sys.stdin.buffer.read())
        sys.stdout.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
