import os

LINE = (
    "Sorry I'm late, boss \u2014 a film crew cast me as 'man with briefcase,' "
    "made me cross eleven times, then replaced me with a taller briefcase."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
