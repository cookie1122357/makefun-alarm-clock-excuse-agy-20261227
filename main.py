"""Entry program for the 'Your Alarm Clock Writes Your Excuse Note' competition."""

from pathlib import Path

EXCUSE_NOTE = (
    "As his loyal 7 AM alarm, I accept full responsibility for letting Dave sleep in; "
    "his snoring sounded like a tiny chainsaw."
)


def main() -> None:
    """Write the alarm clock excuse note to /output/entry.txt."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(f"{EXCUSE_NOTE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
