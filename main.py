import os

ENTRY_TEXT = "Family, fourth 2 a.m. opening: nothing new has moved in, but my respect has officially moved out."


def validate(text):
    if not 1 <= len(text) <= 160:
        raise ValueError("entry text must be 1-160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if text != text.strip():
        raise ValueError("entry text must not have leading or trailing whitespace")
    if not text.endswith("."):
        raise ValueError("entry text must end with a period")
    for phrase in (
        "fourth 2 a.m. opening",
        "nothing new has moved in",
        "my respect has officially moved out",
    ):
        if phrase not in text:
            raise ValueError("entry text missing phrase: %r" % phrase)


def main():
    validate(ENTRY_TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
