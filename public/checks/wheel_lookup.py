"""Synthetic wheel-coefficient fixtures. Python 3.9+, no dependencies.
Run without options for the reference checks. On Linux use --hlog /path/to/hlog
for the black-box checks, optionally with --time for small process timings.
No research database is required. The stored integers are coefficients only.
"""
import argparse
import hashlib
import json
from math import comb
from statistics import median
import subprocess
from time import perf_counter_ns


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def wheel(n):
    rim = [(i, i % n + 1) for i in range(1, n+1)]
    edges = rim + [(0, i) for i in range(1, n+1)]
    return [[sorted(pair), {"t": "q", "n": "1"}] for pair in edges]


def row(i, n, tag=None):
    value = comb(2*n-2, n-1) if tag is None else tag
    return json.dumps({"index": i, "graph": {"edges": wheel(n), "ext": []},
                       "expected": {"t": "q", "n": str(value)}}, separators=(",", ":"))


def validate(lines):
    seen = {}
    for line in lines:
        data = json.loads(line)
        i = data["index"]
        require(type(i) is int and i > 0 and i not in seen, "bad or repeated key")
        edges = data["graph"]["edges"]
        n = len(edges)//2
        require(n >= 3 and edges == wheel(n) and data["graph"]["ext"] == [],
                "wrong labelled fixture")
        # Independently form the central binomial coefficient by recurrence.
        c = 1
        for j in range(1, n):
            c = c * (4*j-2) // j
        require(data["expected"] == {"t": "q", "n": str(c)}, "incorrect coefficient")
        seen[i] = c
    return seen


def payload(lines):
    return ("\n".join(lines)+"\n").encode("ascii")


def invoke(exe, data, key=None):
    # Linux /dev/stdin supplies the fixture without touching an existing file.
    cmd = [exe, "periods", "info" if key is None else "lookup", "--file", "/dev/stdin"]
    if key is not None:
        cmd += ["--index", str(key)]
    start = perf_counter_ns()
    p = subprocess.run(cmd, input=data, capture_output=True, timeout=8)
    ms = (perf_counter_ns()-start)/1e6
    # A malformed line may emit a warning before the answer.
    lines = p.stdout.decode().splitlines()
    return p.returncode, lines[-1].strip() if lines else "", ms


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hlog")
    ap.add_argument("--time", action="store_true")
    args = ap.parse_args()
    if args.time and not args.hlog:
        ap.error("--time requires --hlog")
    good = [row(i, n) for i, n in [(7, 3), (3, 4), (11, 5), (2, 6)]]
    bad = [good[0], "{"] + good[1:]
    changed = [row(7, 3, 17)] + good[1:]
    dup = good + [changed[0]]
    expected = validate(good)
    require(validate(good[::-1]) == expected, "permutation")
    for rows in (bad, changed, dup, dup[::-1]):
        try:
            validate(rows)
        except ValueError:
            continue
        raise RuntimeError("damaged fixture accepted")
    print("reference:", expected, "4 invalid fixtures rejected")
    print("fixture SHA-256:", hashlib.sha256(payload(good)).hexdigest())
    if not args.hlog:
        return
    count = 0
    for rows, entries, skipped in [(good, 4, 0), (bad, 4, 1), (dup, 5, 0)]:
        status, text, _ = invoke(args.hlog, payload(rows))
        require(status == 0 and text.endswith(
            f": {entries} entries (skipped {skipped} malformed rows)"), "info: "+text)
        count += 1
    for rows in [good, good[::-1], bad]:
        for i, value in expected.items():
            status, text, _ = invoke(args.hlog, payload(rows), i)
            require((status, text) == (0, str(value)), f"key {i}: {text}")
            count += 1
    for rows, value in [(changed, 17), (dup, 6), (dup[::-1], 17)]:
        require(invoke(args.hlog, payload(rows), 7)[:2] == (0, str(value)), "conflict")
        count += 1
    require(invoke(args.hlog, payload(good), 1)[0] != 0, "absent key")
    print(count+1, "CLI checks passed")
    if args.time:
        for size in (4, 64, 512):
            data = payload([row(i, 3+(i-1)%4) for i in range(1, size+1)])
            times = []
            for _ in range(10):
                status, text, ms = invoke(args.hlog, data, size)
                require((status, text) == (0, "252"), "timed answer")
                times.append(ms)
            t = times[1:]
            print(size, len(data), "bytes, min/median/max ms",
                  *(round(x, 3) for x in (min(t), median(t), max(t))))


if __name__ == "__main__":
    main()
