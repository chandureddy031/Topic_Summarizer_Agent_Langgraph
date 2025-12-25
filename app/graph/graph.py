from app.graph.states import SummaryState
from app.graph.nodes import generate_topic, generate_summary
from langgraph.graph import StateGraph, END

def build_graph():
    
    graph = StateGraph(SummaryState)
    
    graph.add_node("topic" , generate_topic)
    graph.add_node("summary" , generate_summary)
    
    graph.set_entry_point("topic")
    graph.add_edge("topic" , "summary")
    graph.add_edge("summary" , END)
    
    return graph.compile()

