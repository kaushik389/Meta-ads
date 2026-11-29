#!/usr/bin/env python3
"""
transcript_overlap.py — is this "new" video really new, or a re-cut of a live one?

Editors often cut one testimonial interview into 5–8 versions with different opening lines.
A different hook on the same interview body is still the SAME video for Meta and for your
audience (it competes with the live cut and splits learning). Compare transcripts, not file
names, ids or lengths.

USAGE
  python3 transcript_overlap.py NEW.txt LIVE1.txt [LIVE2.txt ...]
  python3 transcript_overlap.py --first-seconds NEW.txt LIVE.txt   # compare only the first ~40 words (hook check)

Transcripts can come from any speech-to-text (Whisper, YouTube auto-captions, an editor's script).
Translated or original language both work, as long as all files use the same language.

READING THE RESULT (calibrated on a real account)
  3-word phrase overlap  >= 50%  -> same interview body = DUPLICATE (do not launch while the other is live)
                         15–50%  -> related; check the hook and the story by watching both
                         <  15%  -> different video
  Different videos of the same founder on different topics scored 2–5%; re-cuts of one testimonial
  interview scored 54–85%.
"""
import re, sys


def words(path):
    txt = open(path, encoding="utf-8", errors="ignore").read().lower()
    txt = txt.split("]", 1)[-1] if txt.startswith("[") else txt   # drop a "[lang]" prefix if present
    return re.findall(r"[a-z0-9ऀ-ॿ']+", txt)


def grams(w, k=3):
    return {tuple(w[i:i + k]) for i in range(len(w) - k + 1)}


def overlap(a, b, k=3):
    A, B = grams(a, k), grams(b, k)
    if not A or not B:
        return 0.0
    return len(A & B) / min(len(A), len(B))


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    hook = False
    if args and args[0] == "--first-seconds":
        hook, args = True, args[1:]
    if len(args) < 2:
        print(__doc__)
        sys.exit(1)
    new = words(args[0])
    if hook:
        new = new[:40]
    print(f"NEW: {args[0]} ({len(new)} words)")
    for p in args[1:]:
        live = words(p)
        if hook:
            live = live[:40]
        o3 = overlap(new, live, 3)
        o4 = overlap(new, live, 4)
        verdict = "DUPLICATE (same body)" if o3 >= 0.50 else ("RELATED — watch both" if o3 >= 0.15 else "different")
        print(f"  vs {p}: 3-word {o3:.0%} · 4-word {o4:.0%} → {verdict}")


if __name__ == "__main__":
    main()
