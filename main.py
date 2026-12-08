"""One Sentence That Fixes Coding Agents — make.fun Mini entry.

Writes a single paste-ready system-prompt line to /output/entry.txt.
The sentence targets the broken verification loop: agents declaring work
done without running the project's tests, and asserting APIs exist without
reading the real documentation.
"""
import os

SENTENCE = (
    "Before claiming a task done, run the project's tests and quote the "
    "exact check that passed \u2014 never assert an API exists without "
    "reading its real documentation first."
)


def main():
    # Guard: exactly one sentence, 1-200 UTF-8 characters, paste-ready.
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), \
        "entry must be exactly one sentence"
    assert 1 <= len(SENTENCE.encode("utf-8")) <= 200, \
        "entry must be 1-200 UTF-8 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Fresh write of the file only; never chmod, remove, or recreate
    # the output directory itself.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
