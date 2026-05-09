import json
from service.llm import groq_llm
from graph.states import EmailState
from tools.airtable import save_complaint

def extract_complaint(state: EmailState) -> EmailState:
    email_body = state["email_body"]
    prompt =prompt = f"""
Extract complaint information from this email.
Return ONLY a JSON object. No explanation, no markdown, no backticks, no extra text.

Email:
{email_body}

Return exactly this:
{{
    "issue": "description of the problem",
    "urgency": "High",
    "customer_name": "name if mentioned"
}}

Important: urgency must be exactly "High", "Medium", or "Low" with capital first letter.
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
        complaint_data = json.loads(raw)
    except json.JSONDecodeError:
        print(f"❌ JSON parse failed: {raw}")
        complaint_data = {"issue": "Unknown", "urgency": "low", "customer_name": "Unknown"}
        print(f"⚠️ Defaulting complaint data: {complaint_data.get('issue', 'Unknown')}")


        
    save_complaint(complaint_data, email_body)
    return {"complaint_data": complaint_data}

    


