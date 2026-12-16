#!/usr/bin/env python3
"""Deterministic AI-tell, Unicode residue, and fact-preservation scorer (0-100, lower = more human)."""

import argparse
import json
import math
import re
import sys
from pathlib import Path

INVISIBLE_CHARS = {
    "\u200b": "ZERO_WIDTH_SPACE",
    "\u200c": "ZERO_WIDTH_NON_JOINER",
    "\u200d": "ZERO_WIDTH_JOINER",
    "\ufeff": "BOM_ZWNBSP",
    "\u00a0": "NBSP",
}

STAGING_PATTERNS = [
    (r"\bnot just\b", "staging:not_just", 10),
    (r"\bit(?:'s| is) not\b", "staging:its_not", 10),
    (r"\bat its core\b", "staging:at_its_core", 10),
    (r"\ba testament to\b", "cliche:testament_to", 12),
    (r"\bdelve\b", "cliche:delve", 12),
    (r"\btapestry\b", "cliche:tapestry", 12),
    (r"\bpivotal\b", "cliche:pivotal", 10),
    (r"\bgroundbreaking\b", "cliche:groundbreaking", 10),
    (r"\bfoster(?:ing|ed|s)?\b", "cliche:foster", 8),
    (r"\bnavigate the\b", "cliche:navigate_the", 10),
    (r"\bin today(?:'s|s)\b", "cliche:in_todays", 10),
    (r"\bever-evolving\b", "cliche:ever_evolving", 12),
    (r"\bgame-?changer\b", "cliche:game_changer", 10),
    (r"\bseamless(?:ly)?\b", "cliche:seamless", 8),
    (r"\bunlock(?:ing|ed|s)?\b", "cliche:unlock", 8),
]

CHATBOT_PATTERNS = [
    (r"\bgreat question\b", "chatbot:great_question", 15),
    (r"\bcertainly!", "chatbot:certainly", 15),
    (r"\bi hope this helps\b", "chatbot:hope_this_helps", 15),
    (r"\blet(?:'s| us) dive in\b", "chatbot:lets_dive_in", 15),
]

FACT_TOKEN_RE = re.compile(r"(?:\$\d[\d,]*(?:\.\d+)?%?|\b\d+(?:\.\d+)?%|\b(?:19|20)\d{2}\b|\b\d[\d,]*(?:\.\d+)?\b)")


def scrub_unicode(text: str) -> str:
    for ch in INVISIBLE_CHARS:
        repl = " " if ch == "\u00a0" else ""
        text = text.replace(ch, repl)
    return text


def score_text(text: str, source_text: str | None = None) -> dict:
    score = 0
    flags: list[str] = []

    # 1. Em-dashes, en-dashes, double-hyphens
    dash_matches = re.findall(r"—|–|--", text)
    if dash_matches:
        score += min(40, len(dash_matches) * 18)
        flags.append(f"dashes:{len(dash_matches)}")

    # 2. Invisible Unicode residue
    uni_hits = sum(text.count(ch) for ch in INVISIBLE_CHARS)
    if uni_hits:
        score += min(25, uni_hits * 10)
        flags.append(f"invisible_unicode:{uni_hits}")

    # 3. AI staging & cliches
    for pat, label, pts in STAGING_PATTERNS:
        hits = len(re.findall(pat, text, flags=re.IGNORECASE))
        if hits:
            score += pts * hits
            flags.append(f"{label}x{hits}" if hits > 1 else label)

    # 4. Chatbot wrappers
    for pat, label, pts in CHATBOT_PATTERNS:
        hits = len(re.findall(pat, text, flags=re.IGNORECASE))
        if hits:
            score += pts * hits
            flags.append(f"{label}x{hits}" if hits > 1 else label)

    # 5. Sentence-length uniformity (across 5+ sentences)
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if len(s.strip().split()) >= 2]
    if len(sentences) >= 5:
        lengths = [len(s.split()) for s in sentences]
        mean = sum(lengths) / len(lengths)
        std = math.sqrt(sum((x - mean) ** 2 for x in lengths) / len(lengths))
        if std < 2.2:
            score += 12
            flags.append(f"uniform_sentences:std={std:.2f}")

    # 6. Optional fact-preservation diff
    dropped_facts: list[str] = []
    if source_text:
        src_facts = sorted(set(FACT_TOKEN_RE.findall(source_text)))
        dst_norm = text.replace(",", "")
        for fact in src_facts:
            if fact not in text and fact.replace(",", "") not in dst_norm:
                dropped_facts.append(fact)
        if dropped_facts:
            score += min(25, len(dropped_facts) * 8)
            flags.append(f"dropped_facts:{len(dropped_facts)}")

    score = min(100, score)
    verdict = "PASS" if score <= 10 and not dropped_facts else ("WARN" if score <= 25 else "FAIL")
    return {
        "score": score,
        "verdict": verdict,
        "flags": flags,
        "dropped_facts": dropped_facts,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Score text for AI tells (0-100, lower is better).")
    parser.add_argument("--file", help="Path to text file to score (defaults to stdin).")
    parser.add_argument("--source", help="Optional source text file to check for dropped numbers/dates/amounts.")
    parser.add_argument("--clean-unicode", action="store_true", help="Print Unicode-scrubbed text instead of JSON.")
    args = parser.parse_args()

    text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    if args.clean_unicode:
        sys.stdout.write(scrub_unicode(text))
        return 0

    source_text = Path(args.source).read_text(encoding="utf-8") if args.source else None
    result = score_text(text, source_text)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
