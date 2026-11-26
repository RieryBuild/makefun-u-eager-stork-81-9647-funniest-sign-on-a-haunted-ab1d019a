import os

LINE = "NOTICE: Dave haunts the incident bridge. Dead since 2011, 0 words spoken, still blamed in every postmortem."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # One line, no trailing newline: the gate counts it toward the 120 chars.
        f.write(LINE)


if __name__ == "__main__":
    main()
