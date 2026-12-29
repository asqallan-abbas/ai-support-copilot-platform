# AI Support Copilot Platform

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Cost](https://img.shields.io/badge/Runs-100%25%20Free-brightgreen)

A flagship portfolio platform combining the systems modern AI teams actually build:
**RAG knowledge search with citations, voice-call QA scoring, LLM guardrails,
an evaluation harness, and a disclosed-AI calling-agent simulation** — in one clean,
tested, dependency-free Python codebase.

## Architecture

```mermaid
flowchart LR
    U[Customer / Agent] --> G[Guardrails<br/>injection + PII]
    G --> R[RAG Knowledge Search<br/>BM25 + citations]
    G --> Q[Voice QA Scoring<br/>transcript analysis]
    R --> E[Evaluation Harness<br/>faithfulness + pass rate]
    Q --> E
    C[Calling Agent Simulation<br/>disclosed AI + handoff] --> E
```

## Features
- **RAG search** — BM25 retrieval, source citations, faithfulness score, honest escalation when unknown
- **Voice QA** — empathy, resolution steps, compliance signals, frustration risk, QA score /100
- **Guardrails** — prompt-injection blocking, toxicity block, phone/email/card PII redaction
- **Eval harness** — labelled cases, pass rate, regression-ready metrics
- **Calling agent** — simulated outbound call with AI disclosure, consent, human handoff, summary

## Quickstart
```bash
git clone https://github.com/asqallan-abbas/ai-support-copilot-platform.git
cd ai-support-copilot-platform
python3 main.py
python3 -m unittest discover tests -v   # standard library only, no installs
```

## Demo output (summary)
- RAG answers the duplicate-billing question citing `billing`, faithfulness 1.0
- Voice QA scores the sample frustrated-customer call with empathy + resolution signals
- Guardrails block the injection attempt and redact phone/email
- Eval harness reports pass rate across RAG + guardrail cases
- Calling simulation prints the full disclosed-AI conversation and summary

## Roadmap
- [ ] Sentence embeddings + FAISS vector search
- [ ] Free LLM generator (Groq / Gemini free tier) behind an adapter
- [ ] Streamlit UI deployed free
- [ ] Whisper speech-to-text for real call transcripts
- [ ] LangGraph agent loop with tool use and human approval

## Honest positioning
Portfolio project designed around my Data Science, Generative AI and international
voice-support background, built with AI assistance. Sample data only — not a
production system, no real customers. I can explain the architecture and trade-offs.

## License
MIT

## Manager Dashboard

Open [`dashboard/index.html`](dashboard/index.html) in a browser for the manager dashboard view of the platform.

