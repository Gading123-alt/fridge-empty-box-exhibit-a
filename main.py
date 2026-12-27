import os

LINE = (
    "You froze your wedding cake's top tier in me for nine years, Greg, "
    "then ate it alone at 3:12 a.m. the week Lisa left—so I left the empty "
    "box, ribbon and all, on my top shelf for her key-return visit. "
    "She photographed it. Her lawyer opens every hearing with it now."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
