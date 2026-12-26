"""Evaluation harness: faithfulness, relevance, guardrail pass rate."""
from src.rag import KnowledgeBase
from src.guardrails import check_input
def run_evals(kb,cases):
    passed=0; details=[]
    for case in cases:
        if case["type"]=="rag":
            r=kb.answer(case["question"])
            ok=case["expect_source"] in r["citations"] and r["faithfulness"]>=0.9
        else:
            ok=check_input(case["question"])["allowed"]==case["expect_allowed"]
        passed+=ok; details.append({"case":case["question"][:50],"passed":bool(ok)})
    return {"total":len(cases),"passed":passed,
            "eval_score":round(passed/max(1,len(cases)),3),"details":details}
