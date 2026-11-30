#!/usr/bin/env python3
"""
voice_profiler.py — Quantitative Stylometric Voice Profiler (Zero Dependencies)

Analyzes one or more authentic writing samples from the user to extract a
reusable stylometric fingerprint (JSON metrics + readable profile summary).

Usage:
    python3 voice_profiler.py sample1.txt [sample2.txt ...] \
        --out-json profiles/user-voice-metrics.json \
        --register academic
    cat sample.txt | python3 voice_profiler.py --stdin --register narrative
"""

from __future__ import annotations

import argparse
import json
import math
import re
import statistics
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from typing import Any

ABBREV_RE = re.compile(
    r"\b(?:Mr|Mrs|Ms|Dr|Prof|Sr|Jr|St|vs|etc|e\.g|i\.e|U\.S|U\.K|Fig|No|Vol|pp|p|Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec)\.$",
    re.IGNORECASE,
)

CONTRACTIONS_RE = re.compile(
    r"\b(?:i'm|i've|i'll|i'd|you're|you've|you'll|you'd|he's|she's|it's|we're|we've|we'll|we'd|"
    r"they're|they've|they'll|they'd|that's|there's|here's|what's|who's|where's|when's|why's|how's|"
    r"don't|doesn't|didn't|won't|wouldn't|can't|couldn't|shouldn't|isn't|aren't|wasn't|weren't|"
    r"haven't|hasn't|hadn't|let's|ain't)\b",
    re.IGNORECASE,
)

FUNCTION_WORDS = {
    "the", "of", "and", "to", "a", "in", "that", "is", "was", "for", "it", "with",
    "as", "his", "on", "be", "at", "by", "i", "this", "had", "not", "are", "but",
    "from", "or", "have", "an", "they", "which", "one", "you", "were", "all", "her",
    "she", "there", "would", "their", "we", "him", "been", "has", "when", "who",
    "will", "more", "no", "if", "out", "so", "what", "up", "its", "about", "into",
    "than", "them", "can", "only", "other", "new", "some", "could", "these", "may",
    "then", "do", "first", "any", "my", "now", "such", "like", "our", "over", "me",
    "even", "most", "also", "after", "many", "before", "must", "through", "because",
    "while", "where", "however", "therefore", "although", "though", "yet", "still",
    "instead", "rather", "overall", "nevertheless", "moreover", "furthermore",
}

TRANSITION_OPENERS = [
    "however", "therefore", "nevertheless", "nonetheless", "overall", "instead",
    "meanwhile", "furthermore", "moreover", "additionally", "consequently",
    "similarly", "although", "though", "yet", "still", "because", "while",
    "first", "second", "finally", "ultimately", "in fact", "for example",
    "for instance", "as a result", "on the other hand", "at the same time",
    "rather than", "without", "afterwards", "before", "in addition",
]

FIRST_PERSON_RE = re.compile(r"\b(?:i|me|my|mine|myself|we|us|our|ours|ourselves)\b", re.IGNORECASE)


def split_paragraphs(text: str) -> list[str]:
    """Split text into non-empty paragraphs."""
    # Support both blank-line separated and single-newline separated essays
    blocks = [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    if len(blocks) == 1 and "\n" in blocks[0]:
        lines = [ln.strip() for ln in blocks[0].splitlines() if ln.strip()]
        if len(lines) > 1 and sum(len(ln.split()) >= 15 for ln in lines) >= 2:
            return lines
    return blocks


def split_sentences(text: str) -> list[str]:
    """Split text into sentences while respecting abbreviations and decimals."""
    cleaned = re.sub(r"\s+", " ", text.strip())
    if not cleaned:
        return []
    tokens = cleaned.split(" ")
    sentences: list[str] = []
    current: list[str] = []
    for tok in tokens:
        current.append(tok)
        stripped = tok.rstrip('"\')]}')
        if stripped.endswith((".", "!", "?")) and not ABBREV_RE.search(stripped):
            # Avoid splitting on single initials like "A." or decimals like "3.14."
            if re.match(r"^[A-Z]\.$", stripped):
                continue
            sent = " ".join(current).strip()
            if sent:
                sentences.append(sent)
            current = []
    if current:
        sent = " ".join(current).strip()
        if sent:
            sentences.append(sent)
    return sentences


def tokenize_words(text: str) -> list[str]:
    """Extract word tokens preserving internal apostrophes and hyphens."""
    return re.findall(r"[A-Za-z]+(?:['’-][A-Za-z]+)*", text)


def _mtld_one_pass(tokens: list[str], threshold: float = 0.72) -> float:
    if not tokens:
        return 0.0
    factors = 0.0
    types: set[str] = set()
    token_count = 0
    for tok in tokens:
        token_count += 1
        types.add(tok)
        ttr = len(types) / token_count
        if ttr <= threshold:
            factors += 1.0
            types = set()
            token_count = 0
    if token_count > 0:
        ttr = len(types) / token_count
        if ttr < 1.0:
            factors += (1.0 - ttr) / (1.0 - threshold)
    return len(tokens) / factors if factors > 0 else float(len(tokens))


def compute_mtld(words: list[str], threshold: float = 0.72) -> float:
    """Compute bidirectional Measure of Textual Lexical Diversity (McCarthy & Jarvis, 2010)."""
    lowered = [w.lower() for w in words]
    if len(lowered) < 10:
        return round(len(set(lowered)) / max(1, len(lowered)) * 50.0, 2)
    fwd = _mtld_one_pass(lowered, threshold)
    bwd = _mtld_one_pass(list(reversed(lowered)), threshold)
    return round((fwd + bwd) / 2.0, 2)


def analyze_text(text: str, register: str = "general") -> dict[str, Any]:
    """Extract comprehensive stylometric features from raw text."""
    paragraphs = split_paragraphs(text)
    sentences = split_sentences(text)
    words = tokenize_words(text)
    word_count = len(words)
    sent_count = len(sentences)
    para_count = len(paragraphs)

    if word_count == 0:
        raise ValueError("Input text contains no words.")

    sent_lengths = [len(tokenize_words(s)) for s in sentences]
    sent_lengths = [n for n in sent_lengths if n > 0]
    if not sent_lengths:
        sent_lengths = [word_count]

    sent_mean = statistics.mean(sent_lengths)
    sent_std = statistics.stdev(sent_lengths) if len(sent_lengths) > 1 else 0.0
    sent_cv = sent_std / sent_mean if sent_mean > 0 else 0.0
    sent_median = statistics.median(sent_lengths)

    para_lengths = [len(tokenize_words(p)) for p in paragraphs if tokenize_words(p)]
    para_mean = statistics.mean(para_lengths) if para_lengths else float(word_count)
    para_std = statistics.stdev(para_lengths) if len(para_lengths) > 1 else 0.0
    para_cv = para_std / para_mean if para_mean > 0 else 0.0

    lower_words = [w.lower().replace("’", "'") for w in words]
    word_lengths = [len(w) for w in words]
    avg_word_len = statistics.mean(word_lengths)
    long_word_ratio = sum(1 for n in word_lengths if n >= 7) / word_count
    ttr = len(set(lower_words)) / word_count
    mtld = compute_mtld(lower_words)

    # Punctuation per 1,000 words
    scale = 1000.0 / word_count
    em_dashes = len(re.findall(r"—|--", text))
    en_dashes = len(re.findall(r"–", text))
    semicolons = text.count(";")
    colons = text.count(":")
    commas = text.count(",")
    exclamations = text.count("!")
    questions = text.count("?")
    parentheses = text.count("(")

    contractions = len(CONTRACTIONS_RE.findall(text.replace("’", "'")))
    first_person = len(FIRST_PERSON_RE.findall(text))

    # Sentence-length distribution buckets
    short_sents = sum(1 for n in sent_lengths if n <= 10) / len(sent_lengths)
    med_sents = sum(1 for n in sent_lengths if 11 <= n <= 22) / len(sent_lengths)
    long_sents = sum(1 for n in sent_lengths if n >= 23) / len(sent_lengths)

    # Top function words (normalized per 1,000 words)
    func_counts = Counter(w for w in lower_words if w in FUNCTION_WORDS)
    top_function_words = {
        w: round(c * scale, 2) for w, c in func_counts.most_common(20)
    }

    # Sentence-initial transitions
    opener_counts: Counter[str] = Counter()
    for s in sentences:
        s_low = s.lower().strip('"\' ')
        for tr in TRANSITION_OPENERS:
            if s_low.startswith(tr + ",") or s_low.startswith(tr + " "):
                opener_counts[tr] += 1
                break

    # Repeated sentence-opening bigrams (syntactic habits)
    start_bigrams: Counter[str] = Counter()
    for s in sentences:
        sw = tokenize_words(s)
        if len(sw) >= 2:
            start_bigrams[f"{sw[0].lower()} {sw[1].lower()}"] += 1

    return {
        "register": register,
        "updated": str(date.today()),
        "corpus_stats": {
            "word_count": word_count,
            "sentence_count": len(sent_lengths),
            "paragraph_count": para_count,
        },
        "sentence_rhythm": {
            "mean_words": round(sent_mean, 2),
            "median_words": round(sent_median, 2),
            "std_words": round(sent_std, 2),
            "burstiness_cv": round(sent_cv, 3),
            "min_words": min(sent_lengths),
            "max_words": max(sent_lengths),
            "short_pct": round(short_sents * 100, 1),
            "medium_pct": round(med_sents * 100, 1),
            "long_pct": round(long_sents * 100, 1),
        },
        "paragraph_rhythm": {
            "mean_words": round(para_mean, 1),
            "std_words": round(para_std, 1),
            "uniformity_cv": round(para_cv, 3),
        },
        "lexical_profile": {
            "avg_word_length": round(avg_word_len, 2),
            "long_word_pct_7plus": round(long_word_ratio * 100, 1),
            "ttr": round(ttr, 3),
            "mtld": mtld,
            "contractions_per_1k": round(contractions * scale, 2),
            "first_person_per_1k": round(first_person * scale, 2),
        },
        "punctuation_per_1k": {
            "em_dashes": round(em_dashes * scale, 2),
            "en_dashes": round(en_dashes * scale, 2),
            "semicolons": round(semicolons * scale, 2),
            "colons": round(colons * scale, 2),
            "commas": round(commas * scale, 2),
            "exclamations": round(exclamations * scale, 2),
            "questions": round(questions * scale, 2),
            "parentheses": round(parentheses * scale, 2),
        },
        "authentic_transitions": dict(opener_counts.most_common(12)),
        "signature_sentence_starts": {
            k: v for k, v in start_bigrams.most_common(10) if v >= 2
        },
        "top_function_words_per_1k": top_function_words,
    }


def merge_profiles(existing: dict[str, Any], new_profile: dict[str, Any]) -> dict[str, Any]:
    """Merge a new sample profile into an existing multi-register profile store."""
    registers = existing.get("registers", {})
    reg_name = new_profile["register"]
    registers[reg_name] = new_profile
    return {
        "schema_version": "1.0",
        "updated": str(date.today()),
        "primary_register": existing.get("primary_register", reg_name),
        "registers": registers,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Extract quantitative stylometric voice profile from writing samples."
    )
    parser.add_argument("files", nargs="*", help="Path(s) to UTF-8 text files containing user writing.")
    parser.add_argument("--stdin", action="store_true", help="Read sample text from stdin.")
    parser.add_argument(
        "--register",
        default="academic",
        choices=["academic", "narrative", "casual", "professional", "general"],
        help="Writing register of the sample(s).",
    )
    parser.add_argument("--out-json", type=Path, help="Path to write/update voice metrics JSON.")
    parser.add_argument("--merge", action="store_true", help="Merge into existing --out-json instead of overwriting.")
    args = parser.parse_args(argv)

    chunks: list[str] = []
    if args.stdin:
        chunks.append(sys.stdin.read())
    for fp in args.files:
        chunks.append(Path(fp).read_text(encoding="utf-8"))

    raw = "\n\n".join(c.strip() for c in chunks if c.strip())
    if not raw:
        print("Error: Provide at least one input file or --stdin.", file=sys.stderr)
        return 1

    profile = analyze_text(raw, register=args.register)

    if args.out_json:
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        if args.merge and args.out_json.exists():
            existing = json.loads(args.out_json.read_text(encoding="utf-8"))
            payload = merge_profiles(existing, profile)
        else:
            payload = {
                "schema_version": "1.0",
                "updated": str(date.today()),
                "primary_register": args.register,
                "registers": {args.register: profile},
            }
        args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        print(f"Saved voice metrics to {args.out_json}")
    else:
        print(json.dumps(profile, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
