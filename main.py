import os

# v7 final: accounting-flavored excuse — the batch count itself is the alibi.
# Recipe promised a number, the tray delivered one fewer, and the missing
# unit is framed as a bookkeeping error rather than a theft. "showed up"
# reads more natural than "arrived" for cookies appearing on a tray.
LINE = "The recipe said 'makes 24,' but only 23 showed up, so I ate the discrepancy."

assert 1 <= len(LINE) <= 120


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
