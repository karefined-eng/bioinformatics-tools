#!/usr/bin/env python3
"""Tiny offline Rosalind-style CLI for local bioinformatics practice."""
import json
import os
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
PROBLEMS_FILE = BASE / "problems.json"
DATASETS_DIR = BASE / "datasets"
SOLUTIONS_DIR = BASE / "solutions"
STATUS_FILE = BASE / "progress.json"

for d in (DATASETS_DIR, SOLUTIONS_DIR):
    d.mkdir(exist_ok=True)

if not STATUS_FILE.exists():
    STATUS_FILE.write_text("{}")

def load(path, default=None):
    try:
        return json.loads(path.read_text())
    except Exception:
        return default

def save(path, data):
    path.write_text(json.dumps(data, indent=2))

def list_problems():
    problems = load(PROBLEMS_FILE, {})
    progress = load(STATUS_FILE, {})
    if not problems:
        print("No problems defined yet. Add entries to problems.json.")
        return
    print(f"{'ID':<10} {'Title':<40} {'Status'}")
    print("-" * 60)
    for pid, p in problems.items():
        done = "SOLVED" if progress.get(pid) else "open"
        print(f"{pid:<10} {p['title']:<40} {done}")

def view_problem(pid):
    problems = load(PROBLEMS_FILE, {})
    if pid not in problems:
        print(f"Unknown problem: {pid}")
        return
    p = problems[pid]
    print(f"\n=== {p['id']}: {p['title']} ===\n")
    print(p["description"])
    print("\n--- Sample input ---")
    print(p["sample_input"])
    print("\n--- Sample output ---")
    print(p["sample_output"])

def submit(pid, solution_path):
    problems = load(PROBLEMS_FILE, {})
    if pid not in problems:
        print(f"Unknown problem: {pid}")
        return
    p = problems[pid]
    solution_path = Path(solution_path)
    if not solution_path.exists():
        print(f"Solution file not found: {solution_path}")
        return

    dataset = DATASETS_DIR / p.get("dataset_file", f"{pid}.txt")
    expected = p.get("expected_output", "").strip()

    if not dataset.exists():
        print(f"Dataset not found: {dataset}. Place the Rosalind dataset there.")
        return

    try:
        result = subprocess.run(
            [sys.executable, str(solution_path)],
            input=dataset.read_text(),
            capture_output=True,
            text=True,
            timeout=30,
        )
    except subprocess.TimeoutExpired:
        print("Solution timed out (>30s).")
        return

    output = result.stdout.strip()
    if result.returncode != 0:
        print("Solution crashed:")
        print(result.stderr)
        return

    progress = load(STATUS_FILE, {})
    if output == expected:
        progress[pid] = True
        save(STATUS_FILE, progress)
        print("CORRECT  ✓  marked as solved")
    else:
        print("WRONG  ✗")
        print(f"Expected: {expected}")
        print(f"Got:      {output}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python rosalind_cli.py <list|view|submit> [args]")
        print("  list                          list problems and status")
        print("  view <id>                     show problem details")
        print("  submit <id> <solution.py>     run solution and check answer")
        return

    cmd = sys.argv[1]
    if cmd == "list":
        list_problems()
    elif cmd == "view" and len(sys.argv) > 2:
        view_problem(sys.argv[2])
    elif cmd == "submit" and len(sys.argv) > 3:
        submit(sys.argv[2], sys.argv[3])
    else:
        print("Invalid command. See usage above.")

if __name__ == "__main__":
    main()
