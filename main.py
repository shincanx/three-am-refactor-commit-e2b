"""Write the 3 a.m. refactor commit message to entry.txt."""

import os

MESSAGE = (
    "refactor: the cron job now asks permission before waking the database "
    "at 3 a.m., unlike me, and somehow the nightly report arrives eleven "
    "minutes early"
)


def main() -> None:
    if len(MESSAGE) > 160:
        raise ValueError("commit message exceeds the 160-character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")
    print(MESSAGE)


if __name__ == "__main__":
    main()
