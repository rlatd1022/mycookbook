import sys

import frontmatter


def main() -> None:
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <recipe.md>", file=sys.stderr)
        sys.exit(1)

    with open(sys.argv[1], "r", encoding="utf-8") as f:
        post = frontmatter.load(f)
        meta = post.metadata

    for k, v in meta.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
 