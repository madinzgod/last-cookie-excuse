import os

# v8 final: the tin's instruction to share is obeyed in form only.
# Splitting with conscience sounds virtuous, but conscience is an
# abstract partner who cannot claim a half; the em-dash turn reveals
# it never showed up, so eating the whole cookie becomes the
# supposedly reluctant outcome rather than plain greed.
LINE = "The tin said 'share,' so I split it with my conscience—and conscience never showed up."

assert 1 <= len(LINE) <= 120


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
