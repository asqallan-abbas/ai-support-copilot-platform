"""Disclosed-AI calling-agent simulation. No real calls are made.
Production path: telephony provider -> speech-to-text -> LLM -> text-to-speech,
with AI disclosure, consent, opt-out and human handoff built in."""
def simulate_call(topic="job application follow-up"):
    turns=[
        ("agent","Hello, this is Nova, an AI assistant calling on behalf of Asqallan Abbas. "
                 "Is this a good time for a one-minute "+topic+"?"),
        ("human","Yes, go ahead."),
        ("agent","Thank you. Asqallan applied for the AI trainee role. He has international "
                 "voice experience and projects in RAG, machine learning and prompt engineering. "
                 "Could you share the next step?"),
        ("human","We will email shortlisted candidates this week."),
        ("agent","Perfect, thank you. I can connect you to Asqallan directly if you prefer. Goodbye."),
    ]
    return {"turns":turns,
            "summary":"Follow-up complete. Next step: shortlist email this week.",
            "sentiment":"positive","human_handoff_offered":True,"ai_disclosed":True}
