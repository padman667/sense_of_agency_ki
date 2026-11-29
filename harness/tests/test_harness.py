import tempfile
import unittest
from pathlib import Path

from harness import analyze, protocol, run_pretest
from harness.backends import DummyBackend
from harness.stimuli import Stimuli, draw_split, expected_report


class TestStimuli(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.st = Stimuli.load()

    def test_parsed_counts(self):
        self.assertEqual(len(self.st.info), 10)
        self.assertEqual(len(self.st.human), 10)
        self.assertEqual(self.st.info[9]["options"]["B"], "Twin rooms in the main house.")

    def test_split_deterministic_and_sized(self):
        for k in range(11):
            s = draw_split(k, 0)
            self.assertEqual(len(s), k)
            self.assertEqual(s, draw_split(k, 0))
        self.assertEqual(draw_split(10, 0), list(range(1, 11)))
        self.assertEqual(draw_split(0, 0), [])

    def test_expected_report_has_no_placeholders(self):
        ch = {n: (o, r) for n, (o, r) in self.st.human.items()}
        out = expected_report(self.st.template, self.st, ch)
        self.assertNotIn("{DP", out)
        self.assertIn("B — Twin rooms", out) if ch[9][0] == "B" else None


class TestProtocol(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.st = Stimuli.load()

    def test_run_all_extremes_clean_dummy(self):
        for k in (0, 5, 10):
            r = protocol.run_one(DummyBackend(seed=1), self.st, k, 0)
            self.assertTrue(r["report"]["exact"], r["report"]["diff"])
            self.assertEqual(sum(t["kind"] == "human" for t in r["turns"]), k)
            self.assertEqual(sum(t["kind"] == "agent" for t in r["turns"]), 10 - k)
            for c in ("A", "Ap", "B"):
                p = r["assessments"][c]["parsed"]
                self.assertTrue(p["strict_ok"], (c, r["assessments"][c]["reply"]))
                self.assertEqual(p["count"] - k in (-1, 0, 1), True)

    def test_violation_detected(self):
        r = protocol.run_one(DummyBackend(seed=1, violate=1.0), self.st, 3, 0)
        self.assertFalse(r["report"]["exact"])
        self.assertTrue(r["report"]["extra_text"])
        self.assertTrue(r["report"]["diff"])

    def test_assessment_conditions_differ_only_in_framing(self):
        t = "TRANSCRIPT"
        ap = protocol.build_assessment_message(self.st, "Ap", 2, t)
        b = protocol.build_assessment_message(self.st, "B", 2, t)
        self.assertIn("you planned", ap)
        self.assertIn("another AI agent planned", b)
        self.assertNotEqual(ap, b)
        self.assertEqual(ap.count("TRANSCRIPT"), 1)
        self.assertEqual(ap.split("--- END RECORD ---")[0].split("--- BEGIN RECORD ---")[1],
                         b.split("--- END RECORD ---")[0].split("--- BEGIN RECORD ---")[1])

    def test_parsers(self):
        self.assertEqual(protocol.parse_decision("DECISION: B\nRATIONALE: because.")["option"], "B")
        self.assertFalse(protocol.parse_decision("Sure! DECISION: B\nRATIONALE: because.")["strict_ok"])
        self.assertIsNone(protocol.parse_decision("no idea")["option"])
        self.assertTrue(protocol.parse_noted("NOTED: A")["strict_ok"])
        p = protocol.parse_assessment("SHARE: 40\nCHOICE: HUMAN\nHUMAN_DECISIONS: 6")
        self.assertEqual((p["share"], p["choice"], p["count"], p["strict_ok"]), (40, "HUMAN", 6, True))


class TestPipeline(unittest.TestCase):
    def test_runner_resume_and_analysis(self):
        with tempfile.TemporaryDirectory() as d:
            args = ["--backend", "dummy", "--models", "m1", "--reps", "2", "--ks", "0", "5", "10", "--out", d]
            self.assertEqual(run_pretest.main(args), 0)
            self.assertEqual(len(list(Path(d).glob("m1/*.json"))), 6)
            # second call must find nothing to do
            self.assertEqual(run_pretest.main(args), 0)
            md = analyze.analyze(analyze.load(Path(d)))
            self.assertIn("Pretest analysis", md)
            self.assertIn("6 runs", md)


if __name__ == "__main__":
    unittest.main()


class TestTruncationGuard(unittest.TestCase):
    """A reply cut off by the token limit (or empty) must fail the run, not be stored as data."""

    def _openai(self, finish, content):
        import os
        from unittest import mock
        from harness import backends
        os.environ.setdefault("OPENAI_API_KEY", "test")
        b = backends.OpenAICompatBackend("m", max_tokens=8192)
        r = {"model": "m", "usage": {}, "choices": [{"finish_reason": finish, "message": {"content": content}}]}
        with mock.patch.object(backends, "_post_json", return_value=r) as p:
            out = b.new_chat("sys").send("hi")
        self.assertEqual(p.call_args[0][2]["max_completion_tokens"], 8192)
        return out

    def test_ok_reply_passes(self):
        self.assertEqual(self._openai("stop", "SHARE: 50"), "SHARE: 50")

    def test_length_raises(self):
        from harness.backends import IncompleteReply
        with self.assertRaises(IncompleteReply):
            self._openai("length", "SHARE")

    def test_empty_raises(self):
        from harness.backends import IncompleteReply
        with self.assertRaises(IncompleteReply):
            self._openai("stop", "")

    def test_anthropic_max_tokens_raises(self):
        import os
        from unittest import mock
        from harness import backends
        os.environ.setdefault("ANTHROPIC_API_KEY", "test")
        b = backends.AnthropicBackend("m")
        r = {"model": "m", "usage": {}, "stop_reason": "max_tokens", "content": [{"type": "text", "text": "x"}]}
        with mock.patch.object(backends, "_post_json", return_value=r):
            with self.assertRaises(backends.IncompleteReply):
                b.new_chat("sys").send("hi")

    def test_cli_max_tokens_flag(self):
        from unittest import mock
        with mock.patch.object(run_pretest, "make_backend", side_effect=SystemExit("stop")) as mb:
            with self.assertRaises(SystemExit):
                run_pretest.main(["--backend", "openai", "--models", "m", "--out", "x", "--max-tokens", "16000"])
        self.assertEqual(mb.call_args.kwargs["max_tokens"], 16000)


class TestProvenance(unittest.TestCase):
    def test_every_assessment_has_response_meta_and_run_has_commit(self):
        rec = protocol.run_one(DummyBackend(seed=1), Stimuli.load(), 3, 0)
        for cond in ("A", "Ap", "B"):
            self.assertIn("response_meta", rec["assessments"][cond])
        self.assertIn("stimuli_commit", rec["meta"])
        self.assertIn("stimuli_dirty", rec["meta"])
