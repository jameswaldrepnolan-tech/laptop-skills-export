#!/usr/bin/env python3
"""Unit tests for voice_profiler.py and humanize_audit.py."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import humanize_audit  # noqa: E402
import voice_profiler  # noqa: E402


AI_SLOP_SAMPLE = (
    "In today's fast-paced digital world, navigating the multifaceted landscape of modern "
    "education is not just a challenge, but also a transformative journey. Delving into the "
    "intricate tapestry of student growth, we uncover a pivotal interplay of resilience, "
    "creativity, and ambition—underscoring the profound impact of lifelong learning. "
    "Moreover, this groundbreaking paradigm shift serves as a testament to human potential, "
    "highlighting the importance of holistic development, fostering vibrant communities, and "
    "igniting a beacon of hope. Ultimately, the journey ahead is just beginning, and it is "
    "worth noting that this experience shaped me into the person I am today."
)

AUTHENTIC_ESSAY_SAMPLE = (
    "My grandfather's radio sat on the kitchen counter for twelve years, tuned to the same "
    "AM station even when the static drowned out the weather report. Every Saturday morning I "
    "watched him tap the plastic casing twice with his knuckle until the announcer's voice "
    "came back. He never threw broken things away. Instead, he kept a coffee tin of spare "
    "screws under the sink.\n\n"
    "When the dial finally stopped turning in tenth grade, I took the back panel off myself. "
    "I expected a tangled mess of wires. What I found was simpler than I thought: a dried-out "
    "rubber belt and two corroded battery contacts. I scrubbed the contacts with vinegar on a "
    "cotton swab and replaced the belt with a rubber band from a bunch of broccoli. It held "
    "for three days before snapping.\n\n"
    "That failure annoyed me enough to order a real replacement belt online and read a 1984 "
    "repair manual I found on an archive site. Fixing a twenty-dollar radio did not change my "
    "life, and my grandfather still complains that the volume knob feels looser than before. "
    "Still, taking it apart taught me something I use every week in physics lab: most systems "
    "look intimidating only until you open the back cover and trace where the power actually goes."
)


class TestVoiceProfiler(unittest.TestCase):
    def test_analyze_text_basic_metrics(self) -> None:
        profile = voice_profiler.analyze_text(AUTHENTIC_ESSAY_SAMPLE, register="narrative")
        self.assertEqual(profile["register"], "narrative")
        self.assertGreater(profile["corpus_stats"]["word_count"], 150)
        self.assertEqual(profile["corpus_stats"]["paragraph_count"], 3)
        self.assertGreater(profile["sentence_rhythm"]["burstiness_cv"], 0.25)
        self.assertGreater(profile["lexical_profile"]["mtld"], 50.0)
        self.assertEqual(profile["punctuation_per_1k"]["em_dashes"], 0.0)

    def test_empty_text_raises(self) -> None:
        with self.assertRaises(ValueError):
            voice_profiler.analyze_text("   \n\n  ")

    def test_merge_profiles_preserves_registers(self) -> None:
        p1 = voice_profiler.analyze_text(AUTHENTIC_ESSAY_SAMPLE, register="narrative")
        store = {"primary_register": "narrative", "registers": {"narrative": p1}}
        p2 = voice_profiler.analyze_text(
            "However, the data shows a clear limit. Therefore, we must test again. "
            "Experiments require controls before drawing conclusions.",
            register="academic",
        )
        merged = voice_profiler.merge_profiles(store, p2)
        self.assertIn("narrative", merged["registers"])
        self.assertIn("academic", merged["registers"])

    def test_cli_writes_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            in_file = Path(tmp) / "sample.txt"
            out_file = Path(tmp) / "metrics.json"
            in_file.write_text(AUTHENTIC_ESSAY_SAMPLE, encoding="utf-8")
            rc = voice_profiler.main([str(in_file), "--register", "narrative", "--out-json", str(out_file)])
            self.assertEqual(rc, 0)
            data = json.loads(out_file.read_text(encoding="utf-8"))
            self.assertIn("narrative", data["registers"])


class TestHumanizeAudit(unittest.TestCase):
    def test_ai_slop_fails_hard(self) -> None:
        res = humanize_audit.audit_text(AI_SLOP_SAMPLE, mode="essay")
        self.assertEqual(res["verdict"], "FAIL")
        self.assertLess(res["score"], 50)
        cats = {f["category"] for f in res["flags"]}
        self.assertIn("ai_lexicon_tier1", cats)
        self.assertIn("negative_parallelism", cats)
        self.assertIn("participial_tackon", cats)
        self.assertIn("ai_opener", cats)
        self.assertIn("ai_closer", cats)

    def test_authentic_human_essay_passes(self) -> None:
        res = humanize_audit.audit_text(AUTHENTIC_ESSAY_SAMPLE, mode="essay")
        self.assertEqual(res["verdict"], "PASS")
        self.assertGreaterEqual(res["score"], 90)
        self.assertEqual(res["flags"], [])

    def test_adversarial_zero_width_and_homoglyph_caught(self) -> None:
        # Insert zero-width space and Cyrillic 'а' (\u0430) inside Latin word
        poisoned = AUTHENTIC_ESSAY_SAMPLE.replace("radio", "r\u0430dio", 1) + "\u200b"
        res = humanize_audit.audit_text(poisoned, mode="essay")
        self.assertEqual(res["verdict"], "FAIL")
        adv_flags = [f for f in res["flags"] if f["category"] == "adversarial_evasion"]
        self.assertEqual(len(adv_flags), 2)

    def test_voice_profile_drift_flags_em_dash_mismatch(self) -> None:
        base_profile = {
            "primary_register": "academic",
            "registers": {
                "academic": voice_profiler.analyze_text(AUTHENTIC_ESSAY_SAMPLE, register="academic")
            },
        }
        with_em = AUTHENTIC_ESSAY_SAMPLE.replace("Instead, he kept", "Instead—without hesitation—he kept")
        res = humanize_audit.audit_text(with_em, mode="essay", profile_data=base_profile)
        cats = {f["category"] for f in res["flags"]}
        self.assertIn("voice_drift_punctuation", cats)

    def test_abbreviations_not_falsely_split(self) -> None:
        sents = voice_profiler.split_sentences("Dr. Smith visited the U.S. lab in Jan. 2025. He stayed two days.")
        self.assertEqual(len(sents), 2)


if __name__ == "__main__":
    unittest.main()
