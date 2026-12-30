"""Regenerate the fan search with C++17 and audit its output with check.py.

Usage: python -B search.py OUTPUT [--three] [--workers 4] [--parts 128] [--resume]
Use a fresh directory outside the source tree. Keep assertions enabled.
"""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from itertools import groupby
from pathlib import Path
import os
import subprocess
import tempfile
from time import monotonic

import check

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "frames.cpp"


def parse(raw):
    """Read one worker's status and all its records. A zero is explicit."""
    status, body = raw.split("\n", 1)
    done, number, tail = status.split()
    assert done == "done" and tail.startswith("leaves=")
    states, count = int(number), int(tail[7:])
    assert states >= 0 and count >= 0
    blocks = body.split("solution ")
    assert not blocks[0] and len(blocks) == count + 1
    entries = []
    for block in blocks[1:]:
        header, *lines = block.splitlines()
        size, directions = header.split()
        size = int(size)
        assert directions.endswith(",")
        signs = "".join({"1": "+", "-1": "-"}[d] for d in directions[:-1].split(","))
        text = signs + " " + " | ".join(line.strip() for line in lines[:size])
        matrices = {"a": [], "l": []}
        for line in lines[size:]:
            kind, *row = line.split()
            matrices[kind].append(tuple(map(int, row)))
        entries.append((tuple(matrices["a"]), tuple(matrices["l"]), text))
    return states, entries


def replace(path, text):
    pending = path.with_suffix(path.suffix + ".tmp")
    pending.write_text(text, encoding="ascii", newline="\n")
    pending.replace(path)


def publish(directory, counts, groups):
    """Canonical order is independent of scheduling and partition size."""
    def matrix(rows):
        return " | ".join(" ".join(map(str, row)) for row in rows)

    ledger = ["\t".join(check.HEADER)]
    faces = []
    for case in sorted(groups):
        states, total, tally = counts[case]
        columns = (*case, states, total, *(tally[s] for s in check.REASONS))
        ledger.append("\t".join(map(str, columns)))
        faces.append("case " + " ".join(map(str, case)))
        for (a, l), entries in groupby(sorted(groups[case]), key=lambda r: r[:2]):
            faces.append("angles " + matrix(a))
            faces.append("lengths " + matrix(l))
            faces.extend(line for _, _, line in entries)
    replace(directory / "counts.tsv", "\n".join(ledger) + "\n")
    replace(directory / "faces.txt", "\n".join(faces) + "\n")


def jobs(three, parts):
    """Split only the two largest branches. Every depth-four node has one owner."""
    for case in check.cases(three):
        number = {(7, 1, 4): parts, (7, 1, 3): min(parts, 8)}.get(case, 1)
        for i in range(number):
            yield case, number, i


def filename(job):
    (b, h, k), number, i = job
    return f"{b}-{h}-{k}.{i}-of-{number}.txt"


def prepare(out, resume):
    out.mkdir(exist_ok=True, parents=True)
    progress = out / "progress"
    stamp = progress / "source.txt"
    source = SOURCE.read_text(encoding="utf8")
    if any(out.iterdir()):
        if not resume:
            raise ValueError("Use an empty directory or --resume on a previous run.")
        if not stamp.is_file() or stamp.read_text(encoding="utf8") != source:
            raise ValueError("Wrong output directory or changed source. Start a new run.")
    else:
        progress.mkdir()
        replace(stamp, source)
    return progress


def compile_program(k, temp):
    exe = temp / (f"frames-{k}" + (".exe" if os.name == "nt" else ""))
    subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra",
                    f"-DDIMENSION={k}", str(SOURCE), "-o", str(exe)], check=True)
    return exe


def run(out, three, workers, parts, resume):
    progress = prepare(out, resume)
    todo = list(jobs(three, parts))
    missing = [j for j in todo if not (progress / filename(j)).is_file()]
    programs = {}
    with tempfile.TemporaryDirectory(dir=out) as temp:
        # The same pool bounds compilations and worker processes. A worker
        # never needs another worker's files. Output is saved after success.
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for k in sorted({c[2] for c, _, _ in missing}):
                programs[k] = pool.submit(compile_program, k, Path(temp))
            programs = {k: future.result() for k, future in programs.items()}

            def compute(job):
                (b, h, k), number, i = job
                start = monotonic()
                cmd = [str(programs[k]), str(b), str(h), str(number), str(i)]
                p = subprocess.run(cmd, capture_output=True, text=True, encoding="ascii")
                if p.returncode:
                    raise RuntimeError((job, p.returncode, p.stderr))
                raw = p.stderr.strip() + "\n" + p.stdout
                states, entries = parse(raw)
                replace(progress / filename(job), raw)
                return (f"{filename(job)}  states {states}  records {len(entries)}"
                        f"  seconds {monotonic()-start:.1f}")

            print(f"Running {len(missing)} jobs, reusing {len(todo)-len(missing)}.", flush=True)
            for future in as_completed([pool.submit(compute, job) for job in missing]):
                print(future.result(), flush=True)

    groups = {case: [] for case in check.cases(three)}
    states = Counter()
    quadrilaterals = []
    for job in todo:
        case, number, i = job
        count, rows = parse((progress / filename(job)).read_text(encoding="ascii"))
        states[case] += count
        groups[case].extend(rows)
        if case == (7, 1, 4) and number == 128:
            assert not rows and i == len(quadrilaterals)
            quadrilaterals.append(count)
    table = check.verify(groups, states, three)
    expected = check.records(HERE)
    for case, rows in groups.items():
        assert Counter(rows) == Counter(expected[case]), ("record mismatch", case)
    if quadrilaterals:
        assert quadrilaterals == check.parts(HERE)
        lines = ["part\tstates\trecords"]
        lines.extend(f"{i}\t{s}\t0" for i, s in enumerate(quadrilaterals))
        replace(out / "parts.tsv", "\n".join(lines) + "\n")
    publish(out, table, groups)
    print("All branch counts, face records and both row spaces agree.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--three", action="store_true", help="only the 20 branches with H = 3")
    parser.add_argument("--workers", type=int, default=4, help="1 to 6 concurrent jobs")
    parser.add_argument("--parts", type=int, default=128, help="use 1 for an unsplit search")
    parser.add_argument("--resume", action="store_true", help="reuse completed jobs")
    args = parser.parse_args()
    if not 1 <= args.workers <= 6 or not 1 <= args.parts <= 1024:
        parser.error("Use 1 to 6 workers and 1 to 1024 parts.")
    run(args.directory.resolve(), args.three, args.workers, args.parts, args.resume)
