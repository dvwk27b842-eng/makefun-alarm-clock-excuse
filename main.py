import os

LINE = (
    "I did ring at 7:00; after nine snoozes and a flight into "
    "the laundry basket, I clocked out and joined the bedding."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
