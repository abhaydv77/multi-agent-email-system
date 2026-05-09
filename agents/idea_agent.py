import json
from service.llm import groq_llm
from graph.states import EmailState
from tools.airtable import save_idea

def extract_idea(state: EmailState) -> EmailState:
    email_body = state["email_body"]
    prompt = f"""
Extract idea information from this email. Return JSON format:

{{
    "title": "brief title of the idea",
    "description": "detailed description",
    "potential": "potential impact or value"
}}

Email: {email_body}
"""
    response = groq_llm().invoke(prompt)
    raw = response.content.strip()

     # Handle if LLM adds markdown backticks
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    raw = raw.strip()

    try:
        idea_data = json.loads(raw)
    except json.JSONDecodeError:
        print(f"❌ JSON parse failed: {raw}")
        idea_data = {"title": "Unknown",
                      "description": raw,
                        "potential": "Medium"}
        print(f"⚠️ Defaulting idea data: {idea_data.get('title', 'Unknown')}")

    # Save to Airtable
    save_idea(idea_data, email_body)
    return {"idea_data": idea_data}
