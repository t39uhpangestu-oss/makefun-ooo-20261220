from pathlib import Path

AUTO_REPLY = (
    "Out of office until Monday — if this is urgent, please lower "
    "your expectations to 'Monday' and try again then."
)


def main() -> None:
    destinations = (Path("/output"), Path("output"))
    for folder in destinations:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(AUTO_REPLY, encoding="utf-8")
            return
        except OSError:
            continue
    raise RuntimeError("entry.txt could not be written")


if __name__ == "__main__":
    main()
