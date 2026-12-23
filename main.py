"""One Line From Your Suitcase After the Trip.

CHOSEN LINE (v1r, 101 chars): the suitcase itself, first person, speaking
right after the trip. Judged against the house brief:
  1. on-subject: a suitcase speaking right after a trip, with a grievance
     only a suitcase would have ("sat on me", "dragged me", "left me");
  2. makes the traveller feel accused immediately: the whole line is an
     indictment, three things YOU did to it, in a flat list;
  3. deadpan, tired voice: no winking, no stage directions, just the litany
     of what happened to it;
  4. compact and clean: three clauses, one breath, 101 chars, and the
     punchline (abandoned by the door for a week) lands in the back half.
     It covers three of the brief's four images in one line: overpacking
     (sat on to close the zip), the airport floor (dragged across three
     airports), left unopened by the door for a week.

DRAFTS (7 versions written and compared in-session against the judge brief:
suitcase voice, specific grievance, accusation, deadpan tone, compactness):
  v1 (100): "You sat on me to shut the zip, dragged me across three
      airports, and left me by the door for a week."
      CHOSEN (draft). Three concrete grievances covering three brief
      themes, parallel "you did X to me" rhythm, flat deadpan litany,
      punchline in the back half.
  v1r (101): "You sat on me to close the zip, dragged me across three
      airports, and left me by the door for a week."
      REVISED (final): "shut the zip" -> "close the zip". "Close" is the
      standard collocation and reads more deadpan; "shut" is slightly
      colloquial and off. Length 100 -> 101, still well under the 160
      gate (verified by running main.py --check).
  v2 (98): "I carried four pairs of shoes for a three-day trip and you
      wore the same trainers the whole time."
      Sharp accusation ("you wore the same trainers"), concrete count,
      but only one grievance and it leans on the traveller's habit rather
      than the suitcase's own suffering.
  v3 (86): "Three airports, two broken wheels, and one snow globe I never
      asked to smuggle home."
      Very clean list, airport + souvenir themes, but it reads like a
      caption, not a suitcase speaking; no "you" to feel accused by.
  v4 (76): "The airport floor knows my wheels better than you know what's
      inside me."
      Most compact and literary, but a touch clever for a deadpan voice;
      "knows what's inside me" winks where v1 just states the facts.
  v5 (99): "I spent a week by the door holding your dirty laundry hostage
      and you still haven't said hello."
      "Holding hostage" is a nice twist, but the joke is in the middle
      ("hostage") and the ending ("haven't said hello") is soft.
  v6 (109): "You packed a hairdryer for a beach trip, sat on me to shut
      the zip, and blamed me when it wouldn't close."
      Funny and specific, but "blamed me" explains the joke; the suitcase
      editorializes instead of just reporting what happened.
  v7 (118): "I am still holding the swimsuit you wore once, the shoes
      that hurt you, and a souvenir for someone you don't even like."
      Good accusing inventory, but a list of contents is less of a voice
      than a list of mistreatments, and it runs long.
"""

import argparse
import os
import sys
import tempfile

LINE = "You sat on me to close the zip, dragged me across three airports, and left me by the door for a week."

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line against every competition rule. Returns a list of problems."""
    problems = []
    if not line or not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if not 1 <= len(line) <= 160:
        problems.append("length %d is outside 1-160 characters" % len(line))
    if not any(tok in line for tok in (" I ", "I'm", "my ", " me")):
        problems.append("line must be in the suitcase's own voice (needs first person)")
    if not any(tok in line.lower() for tok in ("zip", "airport", "door", "suitcase")):
        problems.append("line must name a concrete suitcase/trip detail")
    return problems


def write_entry(line, path=OUTPUT_PATH):
    """Write the line plus a trailing newline atomically, then set mode 0644."""
    problems = validate(line)
    if problems:
        raise ValueError("invalid line: " + "; ".join(problems))
    data = (line + "\n").encode("utf-8")
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("read-back mismatch: written bytes do not match the line")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the suitcase's one line to /output/entry.txt")
    parser.add_argument("--check", action="store_true",
                        help="validate the line and print its length without writing")
    args = parser.parse_args(argv)
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("ERROR: " + problem, file=sys.stderr)
        return 1
    if args.check:
        print("OK: line is valid, length %d" % len(LINE))
        return 0
    path = write_entry(LINE)
    print("Wrote %d characters to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
