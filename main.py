from pathlib import Path

SENTENCE = "Before claiming a task is done, run the project's own tests and quote the failing output or the exact command that passed; never report success from memory."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
