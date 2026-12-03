"""
run_all.py - reproduce the whole analysis with one command.

    python run_all.py              execute a scratch copy of the notebook, then verify
    python run_all.py --in-place   execute and overwrite the committed notebook
    python run_all.py --check      verify the committed outputs, do not execute

Why a script at all: the graded artefact is a notebook, and a notebook that only
works because a kernel still holds an old variable is a trap for whoever re-runs
it. This executes the notebook against a fresh kernel, then checks that the two
figures were written and that the numbers quoted in the README actually appear in
the output. A clean run of this script is the reproduction claim; if it prints FAIL,
the README should not be trusted until it is understood.

The scratch copy keeps the committed notebook untouched by default, so a failed
experiment never destroys the evidence that the original run succeeded.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOTEBOOK = ROOT / "stroke_paradox_analysis.ipynb"
SCRATCH = ROOT / "_build" / "stroke_paradox_analysis.executed.ipynb"
FIGURES = [
    ROOT / "figures" / "01_stroke_paradox.png",
    ROOT / "figures" / "02_ageing_mechanism.png",
    ROOT / "figures" / "03_decomposition.png",
]

# Numbers the README quotes. If the data files change, these break first, which
# is the point: a silent change in the inputs would otherwise pass unnoticed.
EXPECTED = [
    ("4,268", "merged country-year rows survive the join"),
    ("-37.2%", "fall in the age-standardised rate, 2000-2021"),
    ("+33.6%", "rise in total stroke deaths"),
    ("+12.4%", "growth in total population"),
    ("+18.9%", "rise in the crude rate"),
    ("+111.4%", "growth in the population aged 65+"),
    ("+89.4%", "growth in the ageing multiplier, crude / standardised rate"),
]

IMAGE_OUTPUTS = 3  # one matplotlib figure embedded per chart cell


def fail(msg: str) -> int:
    print(f"FAIL  {msg}")
    return 1


def check_dependencies() -> None:
    missing = []
    for mod in ("pandas", "matplotlib", "nbformat", "nbclient"):
        try:
            __import__(mod)
        except ImportError:
            missing.append(mod)
    if missing:
        print("missing packages: " + ", ".join(missing))
        print("install with: pip install -r requirements.txt")
        raise SystemExit(1)


def execute_notebook() -> Path:
    import nbformat
    from nbclient import NotebookClient

    SCRATCH.parent.mkdir(exist_ok=True)
    shutil.copyfile(NOTEBOOK, SCRATCH)
    nb = nbformat.read(SCRATCH, as_version=4)
    client = NotebookClient(
        nb,
        timeout=600,
        kernel_name="python3",
        resources={"metadata": {"path": str(ROOT)}},
    )
    print(f"executing {NOTEBOOK.name} against a fresh kernel ...", flush=True)
    client.execute()
    nbformat.write(nb, SCRATCH)
    return SCRATCH


def cell_text(cell) -> str:
    """Flatten every textual output of a cell, HTML included.

    The 2000-vs-2021 comparison is a pandas Styler, so its percentages exist only
    inside text/html; searching text/plain alone would silently skip the most
    important numbers in the notebook.
    """
    chunks = []
    for out in cell.get("outputs", []):
        if "text" in out:
            chunks.append("".join(out["text"]))
        data = out.get("data", {})
        for key in ("text/plain", "text/html"):
            if key in data:
                value = data[key]
                chunks.append("".join(value) if isinstance(value, list) else value)
    text = "\n".join(chunks)
    return re.sub(r"<[^>]+>", " ", text)


def verify(path: Path, started: float) -> int:
    import nbformat

    nb = nbformat.read(path, as_version=4)
    blob = "\n".join(cell_text(c) for c in nb.cells)
    elapsed = time.time() - started

    print("\n" + "=" * 66)
    print(f"verifying {path.name}")
    print("=" * 66)

    failures = 0

    print("\nnumbers quoted in the README")
    for needle, label in EXPECTED:
        ok = needle in blob
        print(f"  {'PASS' if ok else 'FAIL'}  {needle:<9} {label}")
        failures += 0 if ok else 1

    print("\nartefacts")
    images = sum(
        1
        for c in nb.cells
        for o in c.get("outputs", [])
        if "image/png" in o.get("data", {})
    )
    ok = images == IMAGE_OUTPUTS
    print(f"  {'PASS' if ok else 'FAIL'}  {images} embedded figure(s), expected {IMAGE_OUTPUTS}")
    failures += 0 if ok else 1

    for fig in FIGURES:
        if not fig.exists():
            print(f"  FAIL  missing {fig.relative_to(ROOT)}")
            failures += 1
            continue
        size_kb = fig.stat().st_size / 1024
        fresh = fig.stat().st_mtime >= started
        note = "written by this run" if fresh else "pre-existing (run was --check?)"
        print(f"  {'PASS' if size_kb > 10 else 'FAIL'}  {fig.name:<28} {size_kb:6.0f} KB  {note}")
        failures += 0 if size_kb > 10 else 1

    print("\n" + "-" * 66)
    print(f"{'PASS' if failures == 0 else 'FAIL'}  {elapsed:,.1f}s, {failures} problem(s)")
    print("-" * 66)
    if failures == 0:
        print("the analysis reproduces; the README numbers are the ones in this run")
    else:
        print("do not quote the README until these are explained")
    return 0 if failures == 0 else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Reproduce the stroke-paradox analysis.")
    ap.add_argument("--in-place", action="store_true",
                    help="write the executed notebook over the committed one")
    ap.add_argument("--check", action="store_true",
                    help="verify the committed notebook without executing")
    args = ap.parse_args()

    started = time.time()
    check_dependencies()

    if args.check:
        if not NOTEBOOK.exists():
            return fail(f"missing {NOTEBOOK.name}")
        return verify(NOTEBOOK, started)

    executed = execute_notebook()
    code = verify(executed, started)

    if args.in_place:
        shutil.copyfile(executed, NOTEBOOK)
        print(f"\ncommitted notebook replaced by {executed.name}")

    print(f"\nscratch copy: {SCRATCH.relative_to(ROOT)} (delete with _build/)")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
