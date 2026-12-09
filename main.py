#!/usr/bin/env python3
"""Best Excuse Wins — one-line excuse for missing a deadline.

Bounty: "Best Excuse Wins"
Slug:   u-cukimbekk-best-excuse-wins-ff0b70e9
Pot:    $2 (10 paid places: 1st $0.63, 2nd $0.43, 3rd $0.30, ..., 10th $0.02)
Gate:   /output/entry.txt UTF-8, 1-140 characters, not whitespace-only.
Judge:  pairwise, z-ai/glm-5.3-flash. Criteria in order:
  1. stays on the subject: a one-line excuse for missing a deadline
  2. sounds like a real excuse a person would say out loud, specific
     voice and detail rather than a generic shrug
  3. earns the laugh from surprise, understatement or a sharp turn
     rather than a stock phrase or an obvious pun
  4. lands on the first reading, joke clear without extra context
  5. keeps the line tight, every word carrying weight

12 drafted variants (pairwise-compared against the judge brief):
  V1  "I asked the deadline for an extension; it replied 'per my last
       email' and I have been in a meeting about it since."   [PICKED]
  V2  "My laptop died at 11:58, and the repair shop quoted me a
       deadline of next Tuesday."
  V3  "I emailed it at 11:59, but the attachment was a photo of my
       lunch, and honestly the lunch looked great."
  V4  "The file was done; my Wi-Fi just spent the morning negotiating
       with the router like a divorce."
  V5  "I was on time, but my laptop opened 47 tabs of research and I
       had to read all of them first."
  V6  "My manager asked for it Friday; I delivered it Friday - just
       the Friday after next, technically."
  V7  "The Wi-Fi went down at 11:58, came back at 12:03, and spent the
       gap judging my life choices."
  V8  "I did the work in my head on the train, and my head has
       excellent handwriting but no email access."
  V9  "I was five minutes early, but the lift stopped on every floor
       to introduce me to people I now owe favours."
  V10 "I completed it at midnight, then slept on it, and my dreams
       filed a change request."
  V11 "I sent it to the printer by mistake, and the printer has been
       holding it hostage for a ransom of one ream."
  V12 "I finished the report, then my cat walked across the keyboard
       and submitted my resignation instead."

Why V1 wins the pairwise comparison:
  - On subject, real voice (criteria 1-2): V1 is an excuse anyone in an
    office has actually lived - asking for an extension - and it speaks
    in the office's own language, "per my last email". V8 (train/head)
    and V10 (dreams filed a change request) are vivid but surreal; they
    read as jokes about excuses rather than excuses a person would say
    out loud. V12's cat is a stock pet gag, and the field already has a
    cat-reply-all line, so it cannot stand out.
  - Surprise / sharp turn (criterion 3): V1's turn is that the deadline
    answers back with corporate passive-aggression, and the consequence
    escalates - the speaker is now stuck in a meeting about the
    extension itself. V2's laugh is a pun on the word "deadline" (the
    repair shop "quoted a deadline"), and the brief says obvious puns
    fall away early. V3 (lunch photo) and V11 (printer hostage) have a
    turn but no escalation: the joke ends at the mishap.
  - Lands first reading (criterion 4): V1 needs no context beyond an
    office inbox; "per my last email" is instantly recognisable. V4
    (Wi-Fi divorcing the router) and V9 (lift introductions) need a
    beat to parse the metaphor.
  - Tightness (criterion 5): V1 is 114 characters and every clause
    earns its place - ask, reply, consequence. V6 ("Friday after next,
    technically") is tighter but its turn is a single word, "technically",
    with no scene behind it; V7's "judging my life choices" is a tacked-on
    flourish after the Wi-Fi already did the work.
  - Net: V1 beats every other variant on the first criterion where they
    differ - a real office voice over surreal gags (V8/V10/V12), a
    situational turn over a word pun (V2), and an escalating second beat
    over a one-step mishap (V3/V11/V5/V7).

Deterministic, standard library only, no network, reads nothing outside
the repo. Writes exactly one line - no trailing newline - to the path
given by --dest (default /output/entry.txt).
"""

import argparse
import hashlib
import sys

ENTRY = (
    "I asked the deadline for an extension; it replied 'per my last "
    "email' and I have been in a meeting about it since."
)

# The 11 drafted variants that were NOT picked (V2-V12 in the header).
# The self-test asserts the submitted line is none of them: a guard
# against accidentally submitting a rejected draft.
NON_PICKED = (
    "My laptop died at 11:58, and the repair shop quoted me a "
    "deadline of next Tuesday.",
    "I emailed it at 11:59, but the attachment was a photo of my "
    "lunch, and honestly the lunch looked great.",
    "The file was done; my Wi-Fi just spent the morning negotiating "
    "with the router like a divorce.",
    "I was on time, but my laptop opened 47 tabs of research and I "
    "had to read all of them first.",
    "My manager asked for it Friday; I delivered it Friday - just "
    "the Friday after next, technically.",
    "The Wi-Fi went down at 11:58, came back at 12:03, and spent the "
    "gap judging my life choices.",
    "I did the work in my head on the train, and my head has "
    "excellent handwriting but no email access.",
    "I was five minutes early, but the lift stopped on every floor "
    "to introduce me to people I now owe favours.",
    "I completed it at midnight, then slept on it, and my dreams "
    "filed a change request.",
    "I sent it to the printer by mistake, and the printer has been "
    "holding it hostage for a ransom of one ream.",
    "I finished the report, then my cat walked across the keyboard "
    "and submitted my resignation instead.",
)

MAX_CHARS = 140


def write_entry(dest: str) -> bytes:
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest: str) -> int:
    data = write_entry(dest)
    text = data.decode("utf-8")
    errors = []
    if "\n" in text or "\r" in text:
        errors.append("output is not a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(f"length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        errors.append("output is whitespace-only")
    if data.endswith(b"\n"):
        errors.append("output has a trailing newline")
    # One sentence: exactly one sentence-ending period, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        errors.append("output is not a single sentence")
    if "deadline" not in text.lower():
        errors.append("output is not about a missed deadline")
    # The picked line must be the picked line: it must not match any
    # of the 11 drafted variants that were rejected in the comparison.
    if text in NON_PICKED:
        errors.append("output matches a rejected draft variant")
    if errors:
        print("SELF-TEST FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("SELF-TEST PASSED")
    print(f"entry: {text}")
    print(f"characters: {len(text)}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the best-excuse entry line.")
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="path to write entry.txt to (default: /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="write the entry and validate it against the gate")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
