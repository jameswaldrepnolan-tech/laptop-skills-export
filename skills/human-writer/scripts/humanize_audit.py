#!/usr/bin/env python3
"""
humanize_audit.py — Deterministic AI-Tell & Stylometric Auditor (Zero Dependencies)

Audits any draft for statistical, lexical, syntactic, structural, adversarial,
and personal-voice-drift AI signals before delivery.

Usage:
    python3 humanize_audit.py draft.txt --mode essay \
        --profile profiles/user-voice-metrics.json
    cat draft.txt | python3 humanize_audit.py --stdin --mode general --json
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
import unicodedata
from pathlib import Path
from typing import Any

# Allow importing shared tokenization helpers from sibling voice_profiler.py
sys.path.insert(0, str(Path(__file__).resolve().parent))
from voice_profiler import (  # noqa: E402
    CONTRACTIONS_RE,
    compute_mtld,
    split_paragraphs,
    split_sentences,
    tokenize_words,
)

# Tier 1: Empirically proven high-excess LLM vocabulary (Kobak et al. 2025, Reinhart/Brown PNAS, WP:AISIGNS)
TIER1_AI_WORDS = {
    "delve", "delves", "delving", "delved", "tapestry", "groundbreaking",
    "unspoken", "camaraderie", "palpable", "fleeting", "solace", "cacophony",
    "amidst", "grapple", "grapples", "grappling", "indelible", "testament",
    "underscore", "underscores", "underscoring", "showcase", "showcases",
    "showcasing", "pivotal", "paramount", "interplay", "intricate", "intricacies",
    "multifaceted", "ever-evolving", "fast-paced", "myriad", "plethora",
    "beacon", "crucible", "kaleidoscope", "symphony", "realm", "nuanced",
    "foster", "fosters", "fostering", "spearhead", "bolster", "encompasses",
    "encompassing", "embark", "embarking", "transformative", "game-changing",
    "cutting-edge", "synergy", "paradigm", "holistic", "overarching",
    "unprecedented", "profoundly", "seamlessly", "meticulously", "vibrant",
    "bustling", "ignite", "ignited", "igniting", "advancements", "labyrinth",
}

# Tier 2: Overused LLM style/hype words (acceptable at very low density, suspicious when clustered)
TIER2_AI_WORDS = {
    "moreover", "furthermore", "additionally", "ultimately", "notably",
    "crucial", "vital", "comprehensive", "robust", "dynamic", "enhance",
    "enhancing", "empower", "streamline", "leverage", "leveraging",
    "resonate", "resonates", "resonating", "landscape", "ecosystem",
    "framework", "roadmap", "profound", "renowned", "stunning", "exemplifies",
    "navigate", "navigating", "journey", "catalyst", "cornerstone",
}

NEGATIVE_PARALLELISM_PATTERNS = [
    re.compile(r"\bnot\s+(?:just|only|merely|simply)\s+[^.;!?\n]{2,70},?\s+but\s+(?:also\s+)?", re.IGNORECASE),
    re.compile(r"\b(?:isn't|is\s+not|wasn't|was\s+not|aren't|are\s+not)\s+(?:just|merely|only|simply)\s+[^.;!?\n]{2,60}[;—-]\s*(?:it's|it\s+is|they're|they\s+are)", re.IGNORECASE),
    re.compile(r"\bmore\s+than\s+(?:just|merely)\s+[^.;!?\n]{2,50},\s+(?:it|this|they)\s+(?:is|was|are|were)", re.IGNORECASE),
    re.compile(r"\bless\s+about\s+[^.;!?\n]{2,50}\s+and\s+more\s+about\b", re.IGNORECASE),
]

PARTICIPIAL_TACKON_RE = re.compile(
    r",\s+(?:highlighting|underscoring|emphasizing|showcasing|reflecting|symbolizing|"
    r"ensuring|demonstrating|illustrating|fostering|cultivating|enhancing|reinforcing|"
    r"cementing|paving\s+the\s+way|serving\s+as|marking\s+a|creating\s+a\s+sense\s+of)\b",
    re.IGNORECASE,
)

BANNED_OPENERS = [
    re.compile(r"^(?:in\s+today's|in\s+an\s+increasingly|in\s+the\s+realm\s+of|in\s+recent\s+years)", re.IGNORECASE),
    re.compile(r"^(?:as\s+we\s+navigate|at\s+its\s+core|when\s+it\s+comes\s+to|it(?:'s|\s+is)\s+no\s+secret\s+that)", re.IGNORECASE),
    re.compile(r"^(?:it\s+is\s+(?:important|worth|crucial)\s+(?:to\s+)?(?:note|noting|mention|mentioning|considering)\s+that)", re.IGNORECASE),
    re.compile(r"^(?:let's\s+dive\s+in|without\s+further\s+ado|picture\s+this:|imagine\s+a\s+world)", re.IGNORECASE),
    re.compile(r"^(?:whether\s+you(?:'re|\s+are)\s+a|here's\s+the\s+thing:|and\s+honestly\?)", re.IGNORECASE),
]

BANNED_CLOSERS = [
    re.compile(r"\b(?:only\s+time\s+will\s+tell|remains\s+to\s+be\s+seen|exciting\s+times\s+lie\s+ahead)\b", re.IGNORECASE),
    re.compile(r"\b(?:no\s+one-size-fits-all|the\s+journey\s+(?:toward|ahead|is\s+just\s+beginning)|is\s+a\s+testament\s+to)\b", re.IGNORECASE),
    re.compile(r"\b(?:in\s+conclusion,|to\s+sum\s+up,|ultimately,\s+(?:the\s+future|it\s+all\s+comes\s+down\s+to|success\s+depends))\b", re.IGNORECASE),
    re.compile(r"\b(?:forever\s+changed\s+(?:my|how\s+I)|shaped\s+me\s+into\s+the\s+person\s+I\s+am\s+today)\b", re.IGNORECASE),
]

DISCURSIVE_HEDGES_RE = re.compile(
    r"\b(?:it\s+is\s+important\s+to\s+note|it\s+is\s+worth\s+noting|it\s+should\s+be\s+noted|"
    r"one\s+might\s+argue|some\s+might\s+say|while\s+there\s+are\s+valid\s+arguments\s+on\s+both\s+sides|"
    r"on\s+the\s+one\s+hand.{0,120}on\s+the\s+other\s+hand|needless\s+to\s+say)\b",
    re.IGNORECASE,
)

# Rule of three: "X, Y, and Z"
TRICOLON_RE = re.compile(
    r"\b[A-Za-z][A-Za-z'-]+(?:\s+[A-Za-z'-]+){0,3},\s+[A-Za-z][A-Za-z'-]+(?:\s+[A-Za-z'-]+){0,3},\s+and\s+[A-Za-z][A-Za-z'-]+",
    re.IGNORECASE,
)

PASSIVE_RE = re.compile(
    r"\b(?:is|are|was|were|be|been|being)\s+[a-z]+(?:ed|en|wn|ht|lt)\b",
    re.IGNORECASE,
)

ZERO_WIDTH_CHARS = {"\u200b", "\u200c", "\u200d", "\ufeff", "\u00ad", "\u2060"}


def detect_adversarial_chars(text: str) -> list[str]:
    """Detect zero-width obfuscation or mixed-script homoglyphs (Cyrillic/Greek in Latin words)."""
    issues: list[str] = []
    zw_count = sum(1 for ch in text if ch in ZERO_WIDTH_CHARS)
    if zw_count > 0:
        issues.append(f"Found {zw_count} invisible/zero-width Unicode characters (instant academic-integrity red flag).")
    homoglyph_words: list[str] = []
    for token in re.findall(r"\S+", text):
        scripts = set()
        for ch in token:
            if ch.isalpha():
                name = unicodedata.name(ch, "")
                if "LATIN" in name:
                    scripts.add("LATIN")
                elif "CYRILLIC" in name:
                    scripts.add("CYRILLIC")
                elif "GREEK" in name:
                    scripts.add("GREEK")
        if "LATIN" in scripts and len(scripts) > 1:
            homoglyph_words.append(token)
    if homoglyph_words:
        issues.append(f"Found mixed-script homoglyph tokens: {homoglyph_words[:5]} (adversarial evasion red flag).")
    return issues


def longest_uniform_run(lengths: list[int], tolerance: int = 3) -> int:
    """Find longest consecutive run of sentences within +/- tolerance words of the run's start."""
    if not lengths:
        return 0
    best = 1
    for i in range(len(lengths)):
        run = 1
        anchor = lengths[i]
        for j in range(i + 1, len(lengths)):
            if abs(lengths[j] - anchor) <= tolerance:
                run += 1
            else:
                break
        if run > best:
            best = run
    return best


def audit_text(
    text: str,
    mode: str = "general",
    profile_data: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Run deterministic stylometric and AI-tell audit on text."""
    paragraphs = split_paragraphs(text)
    sentences = split_sentences(text)
    words = tokenize_words(text)
    word_count = len(words)

    if word_count == 0:
        return {
            "score": 0,
            "verdict": "ERROR",
            "flags": [{"severity": "HIGH", "category": "input", "message": "Empty text provided."}],
            "metrics": {},
        }

    scale = 1000.0 / word_count
    lower_words = [w.lower().replace("’", "'") for w in words]

    sent_lengths = [len(tokenize_words(s)) for s in sentences if tokenize_words(s)]
    if not sent_lengths:
        sent_lengths = [word_count]
    sent_mean = statistics.mean(sent_lengths)
    sent_std = statistics.stdev(sent_lengths) if len(sent_lengths) > 1 else 0.0
    sent_cv = sent_std / sent_mean if sent_mean > 0 else 0.0
    uniform_run = longest_uniform_run(sent_lengths, tolerance=3)

    para_lengths = [len(tokenize_words(p)) for p in paragraphs if tokenize_words(p)]
    para_cv = (
        statistics.stdev(para_lengths) / statistics.mean(para_lengths)
        if len(para_lengths) > 1 and statistics.mean(para_lengths) > 0
        else 0.0
    )

    mtld = compute_mtld(lower_words)
    em_dashes = len(re.findall(r"—|--", text))
    em_dash_rate = em_dashes * scale
    semicolons_rate = text.count(";") * scale
    contractions_rate = len(CONTRACTIONS_RE.findall(text.replace("’", "'"))) * scale
    avg_word_len = statistics.mean(len(w) for w in words)

    # Check user's authentic transitions so we don't penalize their own habits
    user_transitions: set[str] = set()
    ref_reg: dict[str, Any] | None = None
    if profile_data:
        regs = profile_data.get("registers", {})
        if mode == "academic" and "academic" in regs:
            ref_reg = regs["academic"]
        elif mode == "essay" and "narrative" in regs:
            ref_reg = regs["narrative"]
        elif regs:
            primary = profile_data.get("primary_register")
            ref_reg = regs.get(primary) or next(iter(regs.values()))
        if ref_reg:
            user_transitions = set(ref_reg.get("authentic_transitions", {}).keys())

    # 1. Lexical AI tells
    tier1_hits = [w for w in lower_words if w in TIER1_AI_WORDS]
    tier2_hits = [w for w in lower_words if w in TIER2_AI_WORDS and w not in user_transitions]

    # 2. Syntactic / structural tells
    neg_par_hits: list[str] = []
    for pat in NEGATIVE_PARALLELISM_PATTERNS:
        neg_par_hits.extend(m.group(0).strip() for m in pat.finditer(text))

    part_hits = [m.group(0).strip() for m in PARTICIPIAL_TACKON_RE.finditer(text)]
    tricolon_hits = [m.group(0).strip() for m in TRICOLON_RE.finditer(text)]
    hedge_hits = [m.group(0).strip() for m in DISCURSIVE_HEDGES_RE.finditer(text)]
    passive_hits = PASSIVE_RE.findall(text)
    passive_ratio = len(passive_hits) / max(1, len(sent_lengths))

    opener_hits: list[str] = []
    for s in sentences:
        for pat in BANNED_OPENERS:
            if pat.search(s.strip()):
                opener_hits.append(s[:80])
                break

    closer_hits: list[str] = []
    for pat in BANNED_CLOSERS:
        for m in pat.finditer(text):
            closer_hits.append(m.group(0))

    adversarial_issues = detect_adversarial_chars(text)

    # Scoring (start at 100, deduct for verified tells)
    score = 100
    flags: list[dict[str, Any]] = []

    def add_flag(severity: str, category: str, penalty: int, message: str, examples: list[str] | None = None) -> None:
        nonlocal score
        score -= penalty
        item: dict[str, Any] = {"severity": severity, "category": category, "penalty": penalty, "message": message}
        if examples:
            item["examples"] = examples[:5]
        flags.append(item)

    # Adversarial check (hard fail)
    for adv in adversarial_issues:
        add_flag("CRITICAL", "adversarial_evasion", 50, adv)

    # Tier 1 AI words
    if tier1_hits:
        unique_t1 = sorted(set(tier1_hits))
        pen = min(35, len(tier1_hits) * 7)
        add_flag(
            "HIGH",
            "ai_lexicon_tier1",
            pen,
            f"{len(tier1_hits)} Tier-1 high-excess LLM word(s) found ({len(tier1_hits) * scale:.1f}/1k words).",
            unique_t1,
        )

    # Tier 2 AI words (density matters)
    t2_rate = len(tier2_hits) * scale
    if t2_rate > 6.0 and len(tier2_hits) >= 2:
        pen = min(15, int((t2_rate - 4.0) * 1.5))
        add_flag(
            "MEDIUM",
            "ai_lexicon_tier2",
            pen,
            f"Dense Tier-2 LLM style/hype words: {len(tier2_hits)} hits ({t2_rate:.1f}/1k words).",
            sorted(set(tier2_hits)),
        )

    # Em-dash overuse
    max_em_rate = 3.0 if mode != "essay" else 2.5
    if ref_reg and ref_reg.get("punctuation_per_1k", {}).get("em_dashes", 0.0) == 0.0:
        max_em_rate = 1.5
    if em_dash_rate > max_em_rate and em_dashes >= 2:
        pen = min(15, int((em_dash_rate - max_em_rate) * 2.5) + 4)
        add_flag(
            "MEDIUM",
            "em_dash_overuse",
            pen,
            f"High em-dash rate: {em_dashes} em-dashes ({em_dash_rate:.1f}/1k words; threshold {max_em_rate:.1f}).",
        )

    # Negative parallelisms
    if neg_par_hits:
        pen = min(20, len(neg_par_hits) * 6)
        add_flag(
            "HIGH" if len(neg_par_hits) >= 2 else "MEDIUM",
            "negative_parallelism",
            pen,
            f"{len(neg_par_hits)} negative parallelism construction(s) ('not just X, but Y').",
            neg_par_hits,
        )

    # Participial tack-ons
    if part_hits:
        pen = min(18, len(part_hits) * 6)
        add_flag(
            "HIGH" if len(part_hits) >= 2 else "MEDIUM",
            "participial_tackon",
            pen,
            f"{len(part_hits)} superficial '-ing' participial tack-on(s).",
            part_hits,
        )

    # Rule-of-three tricolons
    tri_rate = len(tricolon_hits) * scale
    if tri_rate > 7.5 and len(tricolon_hits) >= 3:
        pen = min(12, int((tri_rate - 6.0) * 1.5))
        add_flag(
            "MEDIUM",
            "rule_of_three",
            pen,
            f"Heavy rule-of-three cadence: {len(tricolon_hits)} tricolons ({tri_rate:.1f}/1k words).",
            tricolon_hits,
        )

    # Banned openers & closers
    if opener_hits:
        add_flag("HIGH", "ai_opener", min(18, len(opener_hits) * 9), f"{len(opener_hits)} stock AI opener(s).", opener_hits)
    if closer_hits:
        add_flag("HIGH", "ai_closer", min(18, len(closer_hits) * 9), f"{len(closer_hits)} cliché AI/essay closer(s).", closer_hits)

    # Discursive hedges
    if hedge_hits:
        add_flag("MEDIUM", "discursive_hedge", min(12, len(hedge_hits) * 4), f"{len(hedge_hits)} discursive hedge cliché(s).", hedge_hits)

    # Burstiness / rhythm checks (meaningful when >= 5 sentences)
    if len(sent_lengths) >= 5:
        if sent_cv < 0.28:
            add_flag(
                "HIGH",
                "low_burstiness",
                14,
                f"Low sentence-length burstiness (CV={sent_cv:.2f}, target >=0.35; mean={sent_mean:.1f}, std={sent_std:.1f}).",
            )
        elif sent_cv < 0.34:
            add_flag(
                "LOW",
                "moderate_burstiness",
                5,
                f"Slightly uniform sentence rhythm (CV={sent_cv:.2f}, target >=0.35).",
            )
        if uniform_run >= 5:
            add_flag(
                "MEDIUM",
                "uniform_sentence_run",
                8,
                f"Found {uniform_run} consecutive sentences of nearly identical length (+/-3 words).",
            )

    # Paragraph uniformity (meaningful when >= 4 paragraphs)
    if len(para_lengths) >= 4 and para_cv < 0.14:
        add_flag(
            "LOW",
            "uniform_paragraphs",
            5,
            f"Very uniform paragraph lengths (CV={para_cv:.2f}, lengths={para_lengths}).",
        )

    # Passive voice check (especially important in college/scholarship essays)
    passive_thresh = 0.25 if mode == "essay" else 0.38
    if len(sent_lengths) >= 5 and passive_ratio > passive_thresh:
        add_flag(
            "LOW",
            "passive_voice",
            5,
            f"Elevated passive-voice heuristic ({passive_ratio:.0%} of sentences; target <= {passive_thresh:.0%} for {mode}).",
        )

    # Voice-profile drift comparison
    voice_drift: dict[str, Any] = {}
    if ref_reg:
        base_sent = ref_reg["sentence_rhythm"]["mean_words"]
        base_wlen = ref_reg["lexical_profile"]["avg_word_length"]
        base_em = ref_reg["punctuation_per_1k"]["em_dashes"]
        base_semi = ref_reg["punctuation_per_1k"]["semicolons"]

        sent_diff = round(sent_mean - base_sent, 2)
        wlen_diff = round(avg_word_len - base_wlen, 2)
        voice_drift = {
            "compared_register": ref_reg.get("register", "unknown"),
            "sentence_mean_delta": sent_diff,
            "avg_word_len_delta": wlen_diff,
            "em_dash_rate_delta": round(em_dash_rate - base_em, 2),
            "semicolon_rate_delta": round(semicolons_rate - base_semi, 2),
        }
        # Flag major thesaurus inflation (word length way above user's natural level)
        if wlen_diff > 0.65:
            add_flag(
                "MEDIUM",
                "voice_drift_thesaurus",
                8,
                f"Vocabulary looks inflated vs. user profile (avg word length {avg_word_len:.2f} vs baseline {base_wlen:.2f}).",
            )
        if base_em == 0.0 and em_dashes >= 1 and mode == "essay":
            add_flag(
                "LOW",
                "voice_drift_punctuation",
                4,
                f"Draft contains {em_dashes} em-dash(es), but user's baseline profile uses 0.0/1k words.",
            )

    score = max(0, min(100, score))
    if score >= 85 and not any(f["severity"] == "CRITICAL" for f in flags):
        verdict = "PASS"
    elif score >= 65 and not any(f["severity"] == "CRITICAL" for f in flags):
        verdict = "REVISE"
    else:
        verdict = "FAIL"

    return {
        "score": score,
        "verdict": verdict,
        "mode": mode,
        "metrics": {
            "word_count": word_count,
            "sentence_count": len(sent_lengths),
            "paragraph_count": len(para_lengths),
            "sentence_mean": round(sent_mean, 2),
            "sentence_std": round(sent_std, 2),
            "burstiness_cv": round(sent_cv, 3),
            "longest_uniform_run": uniform_run,
            "paragraph_cv": round(para_cv, 3),
            "avg_word_length": round(avg_word_len, 2),
            "mtld": mtld,
            "em_dashes_per_1k": round(em_dash_rate, 2),
            "contractions_per_1k": round(contractions_rate, 2),
            "passive_ratio": round(passive_ratio, 3),
        },
        "voice_drift": voice_drift,
        "flags": flags,
    }


def format_report(res: dict[str, Any]) -> str:
    m = res["metrics"]
    lines = [
        f"=== Humanization Audit [{res['verdict']}] — Score: {res['score']}/100 (mode: {res.get('mode', 'general')}) ===",
        f"Words: {m.get('word_count', 0)} | Sentences: {m.get('sentence_count', 0)} | Paragraphs: {m.get('paragraph_count', 0)}",
        f"Rhythm: mean={m.get('sentence_mean')}w, std={m.get('sentence_std')}w, burstiness CV={m.get('burstiness_cv')} (target >=0.35), max uniform run={m.get('longest_uniform_run')}",
        f"Lexical: MTLD={m.get('mtld')} | avg word len={m.get('avg_word_length')} | contractions/1k={m.get('contractions_per_1k')} | em-dashes/1k={m.get('em_dashes_per_1k')}",
    ]
    if res.get("voice_drift"):
        vd = res["voice_drift"]
        lines.append(
            f"Voice Drift (vs {vd['compared_register']}): sent_mean {vd['sentence_mean_delta']:+.2f}w | "
            f"word_len {vd['avg_word_len_delta']:+.2f} | em_dash {vd['em_dash_rate_delta']:+.2f}/1k"
        )
    if res["flags"]:
        lines.append("\nFlagged Issues:")
        for fl in res["flags"]:
            ex = f" -> {fl['examples']}" if fl.get("examples") else ""
            lines.append(f"  [{fl['severity']}] ({fl['category']}, -{fl['penalty']}): {fl['message']}{ex}")
    else:
        lines.append("\nNo AI-tell or voice-drift issues flagged.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Deterministic stylometric & AI-tell auditor.")
    parser.add_argument("file", nargs="?", help="Path to text file to audit.")
    parser.add_argument("--stdin", action="store_true", help="Read draft from stdin.")
    parser.add_argument("--mode", default="general", choices=["essay", "academic", "general"], help="Audit genre mode.")
    parser.add_argument("--profile", type=Path, help="Optional user-voice-metrics.json path for voice-drift check.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    parser.add_argument("--strict", action="store_true", help="Exit 1 unless verdict is PASS.")
    args = parser.parse_args(argv)

    if args.stdin:
        text = sys.stdin.read()
    elif args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    else:
        print("Error: Provide a file path or --stdin.", file=sys.stderr)
        return 1

    profile_data = None
    if args.profile and args.profile.exists():
        profile_data = json.loads(args.profile.read_text(encoding="utf-8"))

    res = audit_text(text, mode=args.mode, profile_data=profile_data)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(format_report(res))

    if args.strict and res["verdict"] != "PASS":
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
