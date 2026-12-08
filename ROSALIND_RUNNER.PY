import glob
import os
import subprocess
from Bio.Seq import Seq


def get_latest_rosalind_file():
    """Finds the newest rosalind_*.txt file in Android Downloads or the current folder."""
    search_paths = [
        os.path.expanduser("~/storage/downloads/rosalind_*.txt"),
        "rosalind_*.txt",
    ]
    files = []
    for path in search_paths:
        files.extend(glob.glob(path))

    if not files:
        raise FileNotFoundError(
            "No rosalind_*.txt file found in Downloads or current folder."
        )

    latest = max(files, key=os.path.getmtime)
    print(f"Loaded dataset: {os.path.basename(latest)}")
    with open(latest, "r", encoding="utf-8") as f:
        return f.read().strip()


def copy_to_clipboard(text):
    """Copies the final output directly to the Android clipboard via Termux:API."""
    try:
        subprocess.run(
            ["termux-clipboard-set"],
            input=str(text),
            text=True,
            check=True,
        )
        print("Copied to Android clipboard!")
    except FileNotFoundError:
        print("(Tip: Install 'termux-api' + Termux:API app to enable auto-copy.)")


def solve(data):
    """
    EDIT ONLY THIS FUNCTION FOR EACH ROSALIND EXERCISE.
    Currently configured for: Transcribing DNA into RNA (RNA)
    """
    dna = Seq(data)
    return dna.transcribe()


if __name__ == "__main__":
    raw_data = get_latest_rosalind_file()
    answer = solve(raw_data)
    print("\n--- RESULT ---")
    print(answer)
    print("--------------")
    copy_to_clipboard(answer)