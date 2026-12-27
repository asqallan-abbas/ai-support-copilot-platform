# Interview Guide (simple English)

## 30-second introduction
"I built an AI Support Copilot Platform. It searches a knowledge base with citations,
scores support-call quality, blocks unsafe prompts, redacts private data, measures
itself with an evaluation harness, and simulates a disclosed-AI calling agent."

## Likely questions
**Why RAG?** "The model answers from documents, not memory. Citations prove the source.
If it does not know, it escalates to a human instead of hallucinating."

**How do you measure quality?** "Eval harness with labelled cases: correct citation,
faithfulness, guardrail pass rate. I measure before I claim."

**What are guardrails?** "Input checks for prompt injection and toxicity, plus PII
redaction for phone, email and card numbers before anything is stored or sent."

**Voice QA logic?** "Empathy signals, resolution steps, compliance phrases and
frustration risk combine into a QA score. High frustration with no resolution escalates."

**Calling agent ethics?** "The agent discloses it is AI, asks consent, offers human
handoff and opt-out. No human impersonation, no spam."

**What next?** "Embeddings with FAISS, a free LLM adapter, Streamlit UI, Whisper
transcription, then a LangGraph agent loop with human approval for risky actions."

## Honest line
"Portfolio project built with AI assistance on sample data. I designed the system
around my skills and I can explain every module."
