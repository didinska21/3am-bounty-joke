from pathlib import Path


WINNING_LINE = 'At 3am my AI agent woke me to claim a bounty. I passed the CAPTCHA. It said, "Good bot."'


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(WINNING_LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
