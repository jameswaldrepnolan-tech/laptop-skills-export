#!/usr/bin/env python3
"""Deep Anti-AI Forensics & Human Cadence Scorer (0-100, lower = more human)."""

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
    (r"\bnot only\b[^.]{1,80}\bbut\b", "staging:not_only_but", 10),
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

ACADEMIC_INFLATION_PATTERNS = [
    (r"\bunderscores?\b", "inflation:underscores", 7),
    (r"\billuminates?\b", "inflation:illuminates", 7),
    (r"\bnuanced\b", "inflation:nuanced", 6),
    (r"\bmultifaceted\b", "inflation:multifaceted", 8),
    (r"\bintricate\b", "inflation:intricate", 6),
    (r"\brealm\b", "inflation:realm", 7),
    (r"\blandscape\b", "inflation:landscape", 6),
    (r"\bbeacon\b", "inflation:beacon", 8),
    (r"\bcornerstone\b", "inflation:cornerstone", 8),
    (r"\bcatalyst\b", "inflation:catalyst", 7),
    (r"\binterplay\b", "inflation:interplay", 8),
    (r"\bmyriad\b", "inflation:myriad", 8),
    (r"\bplethora\b", "inflation:plethora", 8),
    (r"\bfurthermore\b", "inflation:furthermore", 7),
    (r"\bmoreover\b", "inflation:moreover", 7),
    (r"\badditionally\b", "inflation:additionally", 6),
    (r"\bnevertheless\b", "inflation:nevertheless", 6),
    (r"\bultimately\b", "inflation:ultimately", 6),
    (r"\brigorous(?:ly)?\b", "inflation:rigorous", 5),
    (r"\bcompelling\b", "inflation:compelling", 5),
    (r"\bcomprehensive\b", "inflation:comprehensive", 5),
    (r"\bbypassing\b", "inflation:bypassing", 4),
    (r"\binferred\b", "inflation:inferred", 4),
    (r"\banomaly\b", "inflation:anomaly", 4),
    (r"\bcontested\b", "inflation:contested", 4),
    (r"\bcarries a real trade-?off\b", "inflation:carries_tradeoff", 6),
    (r"\bexposes a major\b", "inflation:exposes_major", 6),
    (r"\breveals where\b", "inflation:reveals_where", 5),
]

CHATBOT_PATTERNS = [
    (r"\bgreat question\b", "chatbot:great_question", 15),
    (r"\bcertainly!", "chatbot:certainly", 15),
    (r"\bi hope this helps\b", "chatbot:hope_this_helps", 15),
    (r"\blet(?:'s| us) dive in\b", "chatbot:lets_dive_in", 15),
]

PARTICIPIAL_TAIL_RE = re.compile(
    r",\s+(?:showing|forcing|highlighting|causing|revealing|demonstrating|suggesting|arguing|improving|exposing|creating|leading|making|indicating|illustrating)\b",
    re.IGNORECASE,
)

FORMULAIC_OPENERS = (
    "however",
    "therefore",
    "moreover",
    "furthermore",
    "additionally",
    "nevertheless",
    "ultimately",
    "overall",
    "in conclusion",
    "at the same time",
)

FACT_TOKEN_RE = re.compile(
    r"(?:\$\d[\d,]*(?:\.\d+)?%?|\b\d+(?:\.\d+)?%|\b(?:19|20)\d{2}\b|\b\d[\d,]*(?:\.\d+)?\b)"
)

IB_CASUAL_PATTERNS = [
    (r"\bweird\b", "too_casual:weird", 8),
    (r"\bgear\b", "too_casual:gear", 8),
    (r"\bstuff\b", "too_casual:stuff", 8),
    (r"\bpretty well\b", "too_casual:pretty_well", 7),
    (r"\ba lot of\b", "too_casual:a_lot_of", 6),
    (r"\bkind of\b", "too_casual:kind_of", 7),
    (r"\bsort of\b", "too_casual:sort_of", 7),
    (r"\bhuge\b", "too_casual:huge", 6),
    (r"\bkinda\b", "too_casual:kinda", 10),
    (r"\bgonna\b", "too_casual:gonna", 12),
    (r"\bpeople cared\b", "too_casual:people_cared", 8),
    (r"\bguys\b", "too_casual:guys", 10),
    (r"\btons of\b", "too_casual:tons_of", 8),
    (r"\b(?:don't|can't|won't|didn't|isn't|aren't|wasn't|weren't|it's|that's)\b", "too_casual:contraction", 6),
]


def scrub_unicode(text: str) -> str:
    for ch in INVISIBLE_CHARS:
        repl = " " if ch == "\u00a0" else ""
        text = text.replace(ch, repl)
    return text


def extract_body(text: str) -> str:
    if "=== BODY ===" in text and "=== WORKS CITED ===" in text:
        return text.split("=== BODY ===", 1)[1].split("=== WORKS CITED ===", 1)[0].strip()
    if "\nWorks Cited\n" in text:
        text = text.split("\nWorks Cited\n", 1)[0]
    elif "\nWorks Cited\r\n" in text:
        text = text.split("\nWorks Cited\r\n", 1)[0]
    lines = text.splitlines()
    # Skip common header lines (e.g. TOK Essay / May 2027 / Title / Word count)
    start = 0
    for i, ln in enumerate(lines[:6]):
        if re.match(r"^(TOK Essay|May 20\d{2}|Title \d+:|Word count:)", ln.strip(), re.IGNORECASE):
            start = i + 1
    return "\n".join(lines[start:]).strip()


def score_text(text: str, source_text: str | None = None, mode: str = "default") -> dict:
    body = extract_body(text)
    words = re.findall(r"\b[\w'-]+\b", body)
    word_count = len(words)

    score = 0
    flags: list[str] = []

    # 1. Em-dashes, en-dashes, double-hyphens
    dash_matches = re.findall(r"—|–|--", body)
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
        hits = len(re.findall(pat, body, flags=re.IGNORECASE))
        if hits:
            score += pts * hits
            flags.append(f"{label}x{hits}" if hits > 1 else label)

    # 4. Academic-inflation / LLM-default words
    for pat, label, pts in ACADEMIC_INFLATION_PATTERNS:
        hits = len(re.findall(pat, body, flags=re.IGNORECASE))
        if hits:
            score += pts * hits
            flags.append(f"{label}x{hits}" if hits > 1 else label)

    # 5. Chatbot wrappers
    for pat, label, pts in CHATBOT_PATTERNS:
        hits = len(re.findall(pat, body, flags=re.IGNORECASE))
        if hits:
            score += pts * hits
            flags.append(f"{label}x{hits}" if hits > 1 else label)

    # 6. Participial-tail spam
    part_tails = len(PARTICIPIAL_TAIL_RE.findall(body))
    allowed_tails = max(1, word_count // 250)
    if (word_count < 250 and part_tails >= 2) or (word_count >= 250 and part_tails > allowed_tails):
        excess = part_tails - (1 if word_count < 250 else allowed_tails)
        score += min(20, max(1, excess) * 5)
        flags.append(f"participial_tails:{part_tails}")

    # 7. Formulaic paragraph openers
    paras = [p.strip() for p in re.split(r"\r?\n\s*\r?\n|\r?\n", body) if len(p.split()) >= 15]
    bad_openers = []
    for i, p in enumerate(paras, 1):
        low = p.lower()
        for op in FORMULAIC_OPENERS:
            if re.match(rf"^{re.escape(op)}(?:,|\s)", low):
                bad_openers.append(f"p{i}:{op}")
                break
    if bad_openers:
        score += min(20, len(bad_openers) * 6)
        flags.append(f"formulaic_openers:{','.join(bad_openers)}")

    # 8. Strict burstiness & short-sentence ratio
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", body) if len(s.split()) >= 2]
    sent_lens = [len(s.split()) for s in sentences]
    burstiness_stdev = 0.0
    short_sentence_pct = 0.0
    if len(sent_lens) >= 2:
        mean_len = sum(sent_lens) / len(sent_lens)
        burstiness_stdev = round(math.sqrt(sum((x - mean_len) ** 2 for x in sent_lens) / len(sent_lens)), 2)
        short_count = sum(1 for x in sent_lens if x <= 9)
        short_sentence_pct = round((short_count / len(sent_lens)) * 100.0, 1)

    if len(sent_lens) >= 6:
        if burstiness_stdev < 4.5:
            score += 18
            flags.append(f"low_burstiness:{burstiness_stdev}")
        elif burstiness_stdev < 6.0:
            score += 10
            flags.append(f"flat_burstiness:{burstiness_stdev}")

    if len(sent_lens) >= 10 and short_sentence_pct < 12.0:
        score += 10
        flags.append(f"few_short_sentences:{short_sentence_pct}%")

    # 9. Paragraph symmetry check
    para_cv = None
    if len(paras) >= 4:
        p_lens = [len(re.findall(r"\b[\w'-]+\b", p)) for p in paras]
        p_mean = sum(p_lens) / len(p_lens)
        if p_mean > 0:
            p_std = math.sqrt(sum((x - p_mean) ** 2 for x in p_lens) / len(p_lens))
            para_cv = round(p_std / p_mean, 3)
            if para_cv < 0.14:
                score += 10
                flags.append(f"symmetric_paragraphs:cv={para_cv}")

    # 10. Optional IB formal-register check
    if mode == "ib":
        for pat, label, pts in IB_CASUAL_PATTERNS:
            hits = len(re.findall(pat, body, flags=re.IGNORECASE))
            if hits:
                score += pts * hits
                flags.append(f"{label}x{hits}" if hits > 1 else label)

    # 11. Optional fact-preservation diff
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
        "word_count": word_count,
        "sentences": len(sent_lens),
        "burstiness_stdev": burstiness_stdev,
        "short_sentence_pct": short_sentence_pct,
        "participial_tails": part_tails,
        "para_cv": para_cv,
        "flags": flags,
        "dropped_facts": dropped_facts,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Score text for AI tells (0-100, lower is better).")
    parser.add_argument("--file", help="Path to text file to score (defaults to stdin).")
    parser.add_argument("--source", help="Optional source text file to check for dropped numbers/dates/amounts.")
    parser.add_argument("--clean-unicode", action="store_true", help="Print Unicode-scrubbed text instead of JSON.")
    parser.add_argument("--mode", choices=["default", "ib"], default="default", help="Use 'ib' to enforce formal-plain IB academic register.")
    args = parser.parse_args()

    text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    if args.clean_unicode:
        sys.stdout.write(scrub_unicode(text))
        return 0

    source_text = Path(args.source).read_text(encoding="utf-8") if args.source else None
    result = score_text(text, source_text, mode=args.mode)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
