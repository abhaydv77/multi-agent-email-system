from langgraph.graph import StateGraph, END
from .states import EmailState
# --- Import all agent node functions ---
from agents.classifier import classify_email
from agents.cv_agent import extract_cv
from agents.complaint_agent import extract_complaint
from agents.idea_agent import extract_idea


def route_email(state: EmailState) -> str:
    category = state.get("category", "unknown")

    if category == "cv":
        return "cv_agent"
    elif category == "complaint":
        return "complaint_agent"
    elif category == "idea":
        return "idea_agent"
    else:
        return END  


# -----------------------------------------------
# BUILD GRAPH
# -----------------------------------------------
def build_graph():
    graph = StateGraph(EmailState)

    # 1. Add all nodes
    graph.add_node("classifier",       classify_email)
    graph.add_node("cv_agent",         extract_cv)
    graph.add_node("complaint_agent",  extract_complaint)
    graph.add_node("idea_agent",       extract_idea)

    # 2. Entry point classifier always runs first
    graph.set_entry_point("classifier")

    # 3. After classifier → route based on category
    graph.add_conditional_edges(
        "classifier",       
        route_email,        
        {
            "cv_agent":        "cv_agent",
            "complaint_agent": "complaint_agent",
            "idea_agent":      "idea_agent",
            END:               END,
        }
    )

   
    graph.add_edge("cv_agent",        END)
    graph.add_edge("complaint_agent", END)
    graph.add_edge("idea_agent",      END)

    # 5. Compile and return
    return graph.compile()