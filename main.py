"""Write the grandma one-liner text to /output/entry.txt.

Second editing pass (copywriter 5-pass): cut "this evening"
and "extra" (throat-clearing), kept the quoted wine/when typo
so it reads in one pass, kept twelve/six as concrete stakes,
and left the chair errand last before the sign-off that marks
her typing. 132 -> 119 chars; gate is UTF-8 1-120 chars.
See CANDIDATES.md for the 25 candidates and the gate vs v1.
"""
import os

SETUP = 'Dear, I texted the church group "wine?" instead of "when?" '
CONSEQUENCE = "Twelve ladies are coming at six. "
ERRAND = "Bring chairs. Love, Grandma"
ENTRY = SETUP + CONSEQUENCE + ERRAND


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
