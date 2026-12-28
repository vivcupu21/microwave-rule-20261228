import os

RULE = (
    "Dear colleague, if your soup paints our microwave, please kindly "
    "wipe your masterpiece away — we admire it, just not as a permanent exhibition."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
