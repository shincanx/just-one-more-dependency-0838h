import os

TEXT = (
    "Just one more dependency: I could write it myself, but then I'd have "
    "to maintain it — this way I can blame a stranger's semver at 3 a.m."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
