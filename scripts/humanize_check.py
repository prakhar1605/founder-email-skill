#!/usr/bin/env python3
"""Lint an outreach draft for AI tells, length, and leftover placeholders.

Usage:
    python3 humanize_check.py draft.txt --channel email
    cat draft.txt | python3 humanize_check.py - --channel linkedin-note

Channels: founder, email, followup, referral, linkedin-note, linkedin-dm

A first line starting with "Subject:" is checked as the subject line.
Exit code is 1 if anything FAILs, otherwise 0.
"""

import argparse
import re
import statistics
import sys

# channel -> (min_words, max_words, max_chars)
LIMITS = {
    "email": (60, 160, None),
    "founder": (55, 100, None),  # founder-email body, greeting/sign-off/footer excluded
    "followup": (15, 70, None),
    "referral": (35, 100, None),
    "linkedin-note": (10, 60, 300),
    "linkedin-dm": (25, 110, None),
}

# phrase -> suggestion. Matched case-insensitively on word boundaries.
BANNED = {
    # openers
    "i hope this email finds you well": "cut it, start with the hook",
    "i hope this finds you well": "cut it, start with the hook",
    "hope you're doing well": "cut it",
    "hope you are doing well": "cut it",
    "i came across": "say what you saw: 'Saw your post on X'",
    "i am writing to": "cut it, just say the thing",
    "i'm writing to": "cut it, just say the thing",
    "i wanted to reach out": "cut it",
    "i am reaching out": "cut it",
    "i'm reaching out": "cut it",
    "allow me to introduce": "cut it",
    "my name is": "skip it, they see your name",
    # eager words
    "passionate": "show it with a project instead",
    "excited to": "cut it",
    "thrilled": "cut it",
    "eager to": "cut it",
    "keen interest": "cut it",
    "love the opportunity": "ask directly: 'Open to a 15 min chat?'",
    "would love the opportunity": "ask directly",
    "dream company": "cut it",
    "honored": "cut it",
    # corporate filler
    "leverage": "use",
    "leveraging": "using",
    "utilize": "use",
    "utilizing": "using",
    "synergy": "cut it",
    "robust": "say what it handles, with a number",
    "seamless": "cut it",
    "seamlessly": "cut it",
    "cutting-edge": "cut it",
    "state-of-the-art": "cut it",
    "innovative": "say what is new",
    "dynamic team": "cut it",
    "fast-paced": "cut it",
    "results-driven": "cut it",
    "detail-oriented": "cut it",
    "team player": "cut it",
    "align with": "connect it concretely",
    "aligns with": "connect it concretely",
    "aligned with": "connect it concretely",
    "resonates with": "say what specifically",
    "resonate with": "say what specifically",
    "spearhead": "led / built",
    "spearheaded": "led / built",
    "drive impact": "say the impact",
    "best-in-class": "cut it",
    "world-class": "cut it",
    "game-changer": "cut it",
    "game changer": "cut it",
    "revolutionize": "cut it",
    "revolutionizing": "cut it",
    "proven track record": "give the record",
    "great fit": "show the fit, don't claim it",
    "perfect fit": "show the fit, don't claim it",
    "value-add": "cut it",
    # AI favourites
    "delve": "look at / dig into",
    "tapestry": "cut it",
    "testament": "cut it",
    "realm": "cut it",
    "landscape": "cut it or name the market",
    "journey": "cut it",
    "embark": "start",
    "unlock": "cut it",
    "elevate": "improve",
    "empower": "help",
    "foster": "build",
    "harness": "use",
    "pivotal": "key / cut",
    "paramount": "cut it",
    "intricate": "cut it",
    "multifaceted": "cut it",
    "holistic": "cut it",
    "meticulous": "cut it",
    "furthermore": "cut it or 'also'",
    "moreover": "cut it or 'also'",
    "additionally": "cut it or 'also'",
    "in conclusion": "cut it",
    "it's worth noting": "cut it",
    "notably": "cut it",
    # flattery
    "huge fan": "be specific instead",
    "impressive work": "say what impressed you and why",
    "truly inspiring": "cut it",
    "been following your work": "cite one specific piece instead",
    "incredible team": "cut it",
    # closers
    "i look forward to hearing from you": "end with the ask, then your name",
    "looking forward to hearing from you": "end with the ask, then your name",
    "look forward to your response": "end with the ask",
    "please find attached": "'Resume attached.' or nothing",
    "thank you for your time and consideration": "'Thanks either way.' or nothing",
    "please don't hesitate": "cut it",
    "please do not hesitate": "cut it",
    "at your earliest convenience": "'this week?'",
    "best regards": "just your first name",
    "kind regards": "just your first name",
    "warm regards": "just your first name",
    "sincerely": "just your first name",
}

SOFT_WORDS = ["truly", "genuinely", "incredibly", "deeply", "really excited", "super excited", "absolutely"]

EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]")


def words(text):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-\.%+]*", text)


def sentences(text):
    flat = re.sub(r"\s+", " ", text)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'])", flat)
    return [p.strip() for p in parts if len(words(p)) >= 2]


def check(raw, channel):
    fails, warns = [], []
    lines = raw.strip("\n").splitlines()
    subject = None
    if lines and lines[0].lower().startswith("subject:"):
        subject = lines[0].split(":", 1)[1].strip()
        body = "\n".join(lines[1:]).strip()
    else:
        body = raw.strip()

    low = body.lower()
    wc = len(words(body))
    lo, hi, max_chars = LIMITS[channel]

    # length
    if max_chars and len(body) > max_chars:
        fails.append(f"{len(body)} characters, limit for {channel} is {max_chars}")
    if wc > hi:
        hard = 110 if channel == "founder" else hi * 1.25
        (fails if wc > hard else warns).append(f"{wc} words, aim for {lo}-{hi} on {channel}")
    elif wc < lo:
        warns.append(f"only {wc} words, might be too thin for {channel} (aim {lo}-{hi})")

    # placeholders
    ph = re.findall(r"\{\{?[^}]+\}?\}|\[[A-Z][^\]]{1,40}\]|<[A-Z][^>]{1,40}>|\bTODO\b|\bXXX\b", raw)
    if ph:
        fails.append(f"leftover placeholders: {', '.join(sorted(set(ph))[:5])}")

    # banned phrases
    for phrase, fix in BANNED.items():
        if re.search(r"(?<![a-z])" + re.escape(phrase) + r"(?![a-z])", low):
            fails.append(f'"{phrase}" sounds like AI or a template -> {fix}')

    for w in SOFT_WORDS:
        if re.search(r"\b" + re.escape(w) + r"\b", low):
            warns.append(f'"{w}" is an intensifier, usually cut it')

    # punctuation tells
    if "—" in raw:
        fails.append("em dash (—) found, use a comma or period")
    if re.search(r"\s–\s", raw):
        warns.append("en dash used as a dash, use a comma or period")
    if re.search(r"\w\s-\s\w", body):
        warns.append("' - ' used like a dash mid-sentence, use a comma or period")
    if "!" in body:
        warns.append("exclamation mark, usually remove it")
    if ";" in body:
        warns.append("semicolon, split into two sentences")
    if EMOJI_RE.search(raw):
        fails.append("emoji found, remove it")
    if re.search(r"\*\*[^*]+\*\*|__[^_]+__|^#+\s", body, re.M):
        fails.append("markdown formatting (bold/headers), send plain text")

    # structures
    if re.search(r"\bnot (just|only)\b[^.]{0,60}\b(it'?s|but)\b", low):
        warns.append("'not just X, it's Y' / 'not only X but' pattern, say it plainly")
    if re.search(r"\b\w+, \w+,? and \w+ (solutions|systems|products|team|engineer)", low):
        warns.append("three-adjective list, keep one or replace with a fact")
    if re.search(r"(here'?s the thing|the truth is|the reality is)\s*:", low):
        warns.append("colon reveal ('Here's the thing:'), cut it")

    sents = sentences(body)
    # first word of body (after greeting line)
    body_lines = [l for l in body.splitlines() if l.strip()]
    content = body_lines[1:] if body_lines and re.match(r"^(hi|hey|hello|dear)\b", body_lines[0].lower()) else body_lines
    if content and re.match(r"^i\b", content[0].strip().lower()) and channel in ("email", "founder", "linkedin-dm", "referral"):
        warns.append("body opens with 'I', open with them (their launch, JD line, product)")
    if body_lines and body_lines[0].lower().startswith("dear"):
        warns.append("'Dear' is stiff for startups, use 'Hi {name},'")
    if re.search(r"\b(hiring team|hiring manager|sir/madam|to whom it may concern)\b", low[:80]):
        fails.append("generic greeting, find a real name")

    if len(sents) >= 4:
        i_starts = sum(1 for s in sents if re.match(r"^(i|i'm|i've|i'd|i'll|my)\b", s.lower()))
        if i_starts / len(sents) > 0.5:
            warns.append(f"{i_starts}/{len(sents)} sentences start with I/My, vary them")
        lens = [len(words(s)) for s in sents]
        if statistics.pstdev(lens) < 3.5:
            warns.append("sentence lengths are too even (robotic rhythm), mix short and long")
        if max(lens) > 35:
            warns.append(f"one sentence has {max(lens)} words, split it")

    formal = len(re.findall(r"\b(i am|i have|i would|do not|it is|that is|i will)\b", low))
    contr = len(re.findall(r"\b\w+'(m|ve|d|ll|re|s|t)\b", low))
    if formal >= 2 and contr == 0:
        warns.append("no contractions, use I'm / I've / don't, they read human")

    links = re.findall(r"https?://\S+|\b[\w-]+\.(?:com|dev|io|ai|in|app|co|org)(?:/\S*)?", body)
    if len(set(links)) > 2:
        warns.append(f"{len(set(links))} links, keep one (two max)")

    # subject
    if subject is not None:
        sw = len(subject.split())
        house_format = " | " in subject  # "{Role} at {Company} | Prakhar, IIT Guwahati"
        if sw > 7 and not house_format:
            warns.append(f"subject is {sw} words, aim for 2-6")
        if re.match(r"^(re|fwd?):", subject.lower()):
            fails.append("fake Re:/Fwd: subject")
        if "!" in subject or EMOJI_RE.search(subject):
            fails.append("subject has ! or emoji")
        caps = [w for w in subject.split() if w[:1].isupper() and len(w) > 3]
        if len(caps) >= 3 and len(caps) / max(sw, 1) > 0.6 and not house_format:
            warns.append("subject is Title Case, lowercase reads more internal")
        if re.search(r"\b(opportunit|application for|exploring|passionate|job application)", subject.lower()):
            fails.append("subject reads like a template ('opportunity', 'application for'), make it about them")
    elif channel in ("email", "founder"):
        warns.append("no 'Subject:' line found, add one on the first line")

    return wc, len(body), fails, warns


def check_numbers(raw, profile_text):
    """Every number-like claim in the draft must appear in the profile."""
    norm = lambda x: x.lower().replace(",", "").replace("+", "").rstrip(".")
    prof = norm(profile_text)
    bad = []
    for tok in re.findall(r"\b\d[\d,]*(?:\.\d+)?(?:\+|%|x|k)?", raw):
        n = norm(tok)
        if len(n.rstrip("%xk")) <= 1:  # skip single digits like "2 minutes"
            continue
        if re.fullmatch(r"20\d\d", n):  # years
            continue
        if n not in prof:
            bad.append(tok)
    return sorted(set(bad))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", help="draft file, or - for stdin")
    ap.add_argument("--channel", default="email", choices=sorted(LIMITS))
    ap.add_argument("--profile", help="profile.md; every number in the draft must appear in it")
    a = ap.parse_args()
    raw = sys.stdin.read() if a.path == "-" else open(a.path, encoding="utf-8").read()
    wc, chars, fails, warns = check(raw, a.channel)
    if a.profile:
        bad = check_numbers(raw, open(a.profile, encoding="utf-8").read())
        if bad:
            fails.append(f"numbers not in profile.md (wrong or made up?): {', '.join(bad)}")
    print(f"channel={a.channel} words={wc} chars={chars}")
    for f in fails:
        print(f"FAIL  {f}")
    for w in warns:
        print(f"WARN  {w}")
    if not fails and not warns:
        print("PASS  reads clean")
    elif not fails:
        print("PASS  with warnings, fix them unless they're on purpose")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
