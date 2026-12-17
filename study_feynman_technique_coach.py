"""Coach the Feynman technique: explain simply, find jargon gaps, and score clarity."""
import re
JARGON={"utilize","furthermore","aforementioned","paradigm","synergy","leverage","methodology","subsequently","approximately"}
def analyse(text):
    words=re.findall(r"[A-Za-z']+",text); sentences=[s for s in re.split(r"[.!?]",text) if s.strip()]
    long_words=[w for w in words if len(w)>10]; jargon=[w.lower() for w in words if w.lower() in JARGON]
    avg_len=len(words)/max(len(sentences),1)
    score=100-min(40,len(long_words)*4)-min(30,len(jargon)*10)-max(0,(avg_len-18)*2)
    return {"words":len(words),"sentences":len(sentences),"avg_sentence":round(avg_len,1),
            "long_words":sorted(set(long_words)),"jargon":sorted(set(jargon)),"clarity":max(0,round(score))}
def gap_questions(topic,report):
    qs=[f"Can you explain {topic} to a 10-year-old in two sentences?"]
    for w in report["long_words"][:3]: qs.append(f"What does '{w}' mean in plain words? Give an everyday example.")
    if report["avg_sentence"]>18: qs.append("Which long sentence can you split into two shorter ones?")
    qs.append("What is one example and one non-example?")
    return qs
def main():
    topic="Photosynthesis"
    text=("Photosynthesis is how plants utilize sunlight subsequently to make food. "
          "The plant takes approximately carbon dioxide from air and water from soil. "
          "It releases oxygen, which furthermore helps animals breathe every day.")
    report=analyse(text); print("Topic:",topic); print(report)
    print("Gap questions:")
    for q in gap_questions(topic,report): print(" -",q)
    print("Checklist: teach aloud -> note gaps -> revise source -> simplify again")
if __name__=="__main__": main()
