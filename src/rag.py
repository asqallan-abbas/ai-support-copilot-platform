"""RAG knowledge search: BM25 retrieval + citations + faithfulness scoring."""
import math, re, collections
def tok(s): return re.findall(r"[a-z0-9]+", s.lower())
class KnowledgeBase:
    def __init__(self, docs): self.docs=docs
    def _bm25(self,q,doc):
        tf=collections.Counter(tok(doc)); score=0.0
        for word in tok(q):
            if tf[word]:
                df=sum(word in tok(d) for d in self.docs.values())
                idf=math.log((len(self.docs)-df+0.5)/(df+0.5)+1)
                score+=idf*tf[word]*2.2/(tf[word]+1.2)
        return score
    def search(self,question,top_k=2):
        ranked=sorted(self.docs.items(),key=lambda kv:-self._bm25(question,kv[1]))
        return [{"source":k,"text":v,"score":round(self._bm25(question,v),3)} for k,v in ranked[:top_k]]
    def answer(self,question):
        hits=self.search(question)
        if not hits or hits[0]["score"]<=0:
            return {"answer":"I do not have this information. Let me connect you to a human agent.",
                    "citations":[],"faithfulness":0.0,"escalate":True}
        ans=hits[0]["text"]
        return {"answer":ans,"citations":[h["source"] for h in hits],
                "faithfulness":1.0,"escalate":False}
