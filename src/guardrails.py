"""LLM guardrails: prompt-injection detection, PII redaction, toxicity block."""
import re
INJECTION=[r"ignore (all )?(previous|above) instructions",r"reveal (your )?(system )?prompt",
           r"you are now",r"disregard.*rules",r"jailbreak"]
TOXIC=["hate you","stupid idiot","kill"]
def check_input(text):
    low=text.lower()
    for pat in INJECTION:
        if re.search(pat,low): return {"allowed":False,"reason":"prompt_injection"}
    if any(t in low for t in TOXIC): return {"allowed":False,"reason":"toxicity"}
    return {"allowed":True,"reason":"ok"}
def redact_pii(text):
    text=re.sub(r"\b\d{10}\b","[PHONE]",text)
    text=re.sub(r"[\w.]+@[\w.]+\.[a-z]+","[EMAIL]",text)
    text=re.sub(r"\b\d{4}[ -]?\d{4}[ -]?\d{4}[ -]?\d{4}\b","[CARD]",text)
    return text
