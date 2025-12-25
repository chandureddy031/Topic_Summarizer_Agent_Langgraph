from app.graph.llm import llm
from app.graph.states import SummaryState


def generate_topic(state: SummaryState):
    prompt = (
        f"Give a professional 1–2 word title for the topic: "
        f"{state['Topic']}"
    )
    resp = llm.invoke(prompt)  

    return {
        "Title": resp.strip()
    }


def generate_summary(state: SummaryState):
    prompt = f"""
Topic: {state['Title']}

Write:
1) A short explanation in 5–6 lines
2) 3–5 bullet points

Return ONLY in this format:

Summary:
<text>

KeyPoints :
- point
- point
"""
    resp = llm.invoke(prompt)   
    summary, points = resp.split("KeyPoints :")

    key_points = [
        p.strip("- ").strip()
        for p in points.split("\n")
        if p.strip()
    ]

    return {
        "summary": summary.replace("Summary:", "").strip(),
        "key_points": key_points
    }
