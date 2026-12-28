"""Write the fridge's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "At 2:47 a.m. you drank pickle brine straight from the jar in my light, "
    "so I relabeled it 'soup' to make the lie official."
)


def main() -> None:
    # Guard the bounty contract: exactly one line, 1-280 characters.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 280
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
