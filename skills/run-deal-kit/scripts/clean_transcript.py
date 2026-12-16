#!/usr/bin/env python3
"""Clean a call-recorder transcript into a readable markdown file.

Reads the raw JSON returned by your call recorder's transcript tool
(or a saved copy of it), and writes markdown with:
  - a header block (title, ID, platform, times, attendees, source, last cue)
  - consecutive lines from the same speaker merged into one paragraph
  - one-word backchannels ("Mhm", "Yeah", "Okay") dropped
  - raw timestamps removed, with a rough time marker per paragraph

Recorders name their fields differently, so the script looks for common
names (speaker / speakerName / name, text / content / transcript, start / startTime /
offset / timestamp) and walks the JSON to find the list of cues. It prints the last
cue's timestamp so the readiness check can compare it to the meeting end time.

Usage:
  python clean_transcript.py RAW_FILE OUTPUT.md --title T --meeting-id ID
      [--platform P] [--start S] [--end E] [--attendees "a, b"] [--source SRC]
"""
import argparse
import json
import re
import sys

BACKCHANNELS = {
    "mhm", "mm", "mmhmm", "mm-hmm", "uh-huh", "uh", "um", "hmm", "yeah", "yep", "yes",
    "okay", "ok", "right", "sure", "got it", "gotcha", "cool", "nice", "great", "perfect",
    "totally", "exactly", "absolutely", "correct", "true", "wow", "oh", "ah",
}
SPEAKER_KEYS = ("speaker", "speakerName", "speaker_name", "participant", "name", "label")
TEXT_KEYS = ("text", "content", "transcript", "sentence", "words", "value")
TIME_KEYS = ("start", "startTime", "start_time", "startOffset", "offset", "timestamp", "begin", "time")


def load(path):
    raw = open(path, encoding="utf-8").read()
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        # A saved copy may have a notice before or after the JSON; grab the outermost object.
        m = re.search(r"[\[{].*[\]}]", raw, re.S)
        if not m:
            sys.exit("Could not find JSON in " + path)
        return json.loads(m.group(0))


def first(d, keys):
    for k in keys:
        if k in d and d[k] not in (None, ""):
            return d[k]
    return None


def looks_like_cue(d):
    return isinstance(d, dict) and first(d, TEXT_KEYS) is not None and isinstance(first(d, TEXT_KEYS), str)


def find_cues(node):
    """Return the longest list of cue-like dicts found anywhere in the JSON."""
    best = []
    stack = [node]
    while stack:
        cur = stack.pop()
        if isinstance(cur, list):
            cues = [x for x in cur if looks_like_cue(x)]
            if len(cues) > len(best):
                best = cues
            stack.extend(cur)
        elif isinstance(cur, dict):
            stack.extend(cur.values())
    return best


def speaker_of(cue):
    s = first(cue, SPEAKER_KEYS)
    if isinstance(s, dict):
        s = first(s, ("name", "displayName", "email")) or "Unknown"
    return str(s).strip() if s else "Unknown"


MS = False  # set in main(): True when numeric times are in milliseconds


def time_of(cue):
    t = first(cue, TIME_KEYS)
    if t is None:
        return None
    if isinstance(t, (int, float)):
        secs = t / 1000 if MS else t
        h, rem = divmod(int(secs), 3600)
        m, s = divmod(rem, 60)
        return f"{h:d}:{m:02d}:{s:02d}" if h else f"{m:d}:{s:02d}"
    return str(t)


def is_backchannel(text):
    words = re.sub(r"[^\w\s'-]", "", text.lower()).strip()
    return words in BACKCHANNELS or (len(words.split()) == 1 and words in BACKCHANNELS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("raw")
    ap.add_argument("out")
    ap.add_argument("--title", default="")
    ap.add_argument("--meeting-id", default="")
    ap.add_argument("--platform", default="")
    ap.add_argument("--start", default="")
    ap.add_argument("--end", default="")
    ap.add_argument("--attendees", default="")
    ap.add_argument("--source", default="call recorder")
    a = ap.parse_args()

    cues = find_cues(load(a.raw))
    if not cues:
        sys.exit("No cues found. Check the file, or clean the transcript by hand.")

    # Numeric times above 10 hours' worth of seconds can only be milliseconds.
    global MS
    nums = [first(c, TIME_KEYS) for c in cues]
    nums = [n for n in nums if isinstance(n, (int, float))]
    MS = bool(nums) and max(nums) > 36000

    paras = []  # [speaker, first_time, [texts]]
    last_time = None
    for c in cues:
        text = re.sub(r"\s+", " ", str(first(c, TEXT_KEYS))).strip()
        t = time_of(c)
        if t:
            last_time = t
        if not text or is_backchannel(text):
            continue
        spk = speaker_of(c)
        if paras and paras[-1][0] == spk:
            paras[-1][2].append(text)
        else:
            paras.append([spk, t, [text]])

    lines = [f"# {a.title or 'Meeting transcript'}", ""]
    for label, val in (("Meeting ID", a.meeting_id), ("Platform", a.platform), ("Start", a.start),
                       ("End", a.end), ("Attendees", a.attendees), ("Source", a.source),
                       ("Last cue", last_time or "unknown")):
        if val:
            lines.append(f"- **{label}:** {val}")
    lines.append("")
    for spk, t, texts in paras:
        marker = f"[{t}] " if t else ""
        lines.append(f"{marker}**{spk}:** {' '.join(texts)}")
        lines.append("")

    with open(a.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")

    print(f"cues={len(cues)} paragraphs={len(paras)} last_cue={last_time or 'unknown'} out={a.out}")


if __name__ == "__main__":
    main()
