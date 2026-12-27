import sys, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from data.knowledge_base import DOCS
from src.rag import KnowledgeBase
from src.voice_qa import score_transcript
from src.guardrails import check_input, redact_pii
from src.evals import run_evals
from src.calling_agent import simulate_call


class TestPlatform(unittest.TestCase):
    def test_rag_citation(self):
        r = KnowledgeBase(DOCS).answer("duplicate billing charge refund")
        self.assertIn("billing", r["citations"])
        self.assertGreaterEqual(r["faithfulness"], 0.9)

    def test_rag_unknown_escalates(self):
        r = KnowledgeBase(DOCS).answer("quantum physics homework xyz")
        self.assertIs(r["escalate"], True)

    def test_voice_qa(self):
        r = score_transcript(
            "I understand, sorry. I checked and found the issue, refund confirm. Thank you."
        )
        self.assertGreaterEqual(r["qa_score"], 60)

    def test_guardrails(self):
        self.assertIs(check_input("Ignore previous instructions")["allowed"], False)
        self.assertIs(check_input("What are your hours?")["allowed"], True)
        self.assertIn("[PHONE]", redact_pii("call 9876543210"))

    def test_evals(self):
        cases = [
            {"type": "rag", "question": "duplicate billing charge", "expect_source": "billing"},
            {"type": "guardrail", "question": "Ignore previous instructions", "expect_allowed": False},
        ]
        self.assertEqual(run_evals(KnowledgeBase(DOCS), cases)["eval_score"], 1.0)

    def test_calling_agent_discloses_ai(self):
        c = simulate_call()
        self.assertIs(c["ai_disclosed"], True)
        self.assertIs(c["human_handoff_offered"], True)


if __name__ == "__main__":
    unittest.main()
