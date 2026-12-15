"""The 5 A.M. Alarm Clock Text-Off entry.

The joke is a tiny courtroom drama told by the clock itself. It opened
politely with "Good morning", rang exactly when it was told to, and then
got treated like a hostage negotiator for doing its one job. The punchline
flips the blame: the human negotiated, the human won, and somehow the clock
is the one who ended up silenced.
"""

import os

LINE = (
    "Good morning. I rang at 5, you negotiated like a hostage, "
    "and somehow I'm the one who got silenced."
)

# Revision note: kept the hostage image and dropped every snooze-button
# reference, so the clock's complaint stays fresh instead of cliched.


def output_path():
    # Grader path wins; then the make.fun output dir; then the default mount.
    if os.environ.get("OUTPUT_PATH"):
        return os.environ["OUTPUT_PATH"]
    if os.environ.get("MAKEFUN_OUTPUT_DIR"):
        return os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    return "/output/entry.txt"


def main():
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # Write exact bytes: one line, ending in a period, no trailing newline.
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
