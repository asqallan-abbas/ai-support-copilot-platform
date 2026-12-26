"""Voice/call transcript QA scoring."""
def score_transcript(transcript):
    low=transcript.lower()
    empathy=sum(w in low for w in ["understand","sorry","thank you","i hear you"])
    resolution=sum(w in low for w in ["checked","found","refund","resolved","confirm","fixed"])
    compliance=sum(w in low for w in ["ai assistant","consent","recorded","opt out","human agent"])
    frustration="high" if any(w in low for w in ["frustrated","angry","again","worst"]) else "low"
    total=min(100, empathy*15+resolution*12+compliance*10+20)
    return {"qa_score":total,"empathy_signals":empathy,"resolution_steps":resolution,
            "compliance_signals":compliance,"frustration_risk":frustration,
            "escalation_needed": frustration=="high" and resolution==0}
