"""Write the one-line excuse for the missed 9 AM call."""

import os

# Named pet, direct cause, punch word last; no alarm or traffic.
LINE = "Sorry, my rabbit Pickle ate the router cable."


def main():
    assert 1 <= len(LINE) <= 120
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
