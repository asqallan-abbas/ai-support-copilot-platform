# Deploy Free Guide

## 1. GitHub (free)
1. Create a new public repository: `ai-support-copilot-platform`
2. Upload this folder (web upload or git push). Never upload API keys or `.env`.
3. Add topics: `rag`, `llm`, `ai-agents`, `guardrails`, `evaluation`, `python`
4. Pin the repository on your profile.

## 2. Streamlit Community Cloud (free)
1. Add a small `app.py` Streamlit UI wrapping `src/` modules.
2. Go to share.streamlit.io, sign in with GitHub, deploy the repo.
3. Put any free LLM keys in Streamlit secrets, never in code.

## 3. Free LLM upgrades (no card)
- Groq free tier: fast LLM + Whisper speech-to-text
- Google AI Studio: free Gemini Flash models
- OpenRouter `:free` models
Rule: if a site asks for a card, stop and switch provider.

## 4. Demo checklist
- README demo output visible, tests passing badge, 60-second screen recording,
  live Streamlit link, architecture diagram, honest sample-data note.
