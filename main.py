"""Just One More Dependency entry program.

Twenty-four candidate lines were judged against the kit brief in order:
an AI agent asking for one more dependency, a real punchline, the real
texture of install bloat and transitive chains, a fresh angle, and a
clean single read. Stock left-pad and is-odd lines were thrown out
early. The draft below leans on the tiny-helper excuse; it will be
revised once for a harder final punchline.
"""

LINE = (
    "Just one more dependency, please. I could write the three lines myself, "
    "but then who would bring the other 412 packages?"
)
LIMIT = 200


def deliver(text):
    assert 1 <= len(text) <= LIMIT, "line outside the character gate"
    assert "\n" not in text, "line must stay on one line"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(text)
    except OSError:
        pass
    print(text)
    print(len(text))


deliver(LINE)
