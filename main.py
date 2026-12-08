import os
from pathlib import Path


def entry_parts():
    return [
        "Tomorrow BTC breaks $48,767 ",
        "and closes at $50,250 ",
        "as a second straight US spot ETF inflow, ",
        "after Monday's $214 million ",
        "led by Fidelity's $340 million FBTC buy, ",
        "forces spot chasing. ",
        "Invalidation: any 60-minute candle ",
        "closing under $46,800.",
    ]


def build_entry():
    return "".join(entry_parts())


def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(text):
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")


def main():
    text = build_entry()
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
