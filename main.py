"""Write the grandma one-liner text to /output/entry.txt.

Second editing pass (copywriter 5-pass): cut "Dear," / "this
morning" / "went and" (throat-clearing), kept "good" before
Tupperware (the grandma tell; dropping it was tested and
rejected), revenge prop lands last before the sign-off that
marks her typing. 118 -> 91 chars; gate is UTF-8 1-120 chars.
"""
import os

SETUP = "Your grandpa hid my glasses again, so I hid his teeth "
REVEAL = "in the good Tupperware. Love, Grandma"
ENTRY = SETUP + REVEAL


def validate(text: str) -> str:
    assert 1 <= len(text) <= 120, len(text)
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
