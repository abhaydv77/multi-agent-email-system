import json
from service.llm import groq_llm
from graph.states import EmailState
from tools.airtable import save_cv

def extract_cv(state: EmailState) -> dict:
    email_body = state["email_body"]

    prompt = f"""
Extract CV information from this email.
Return ONLY a JSON object, no explanation, no markdown, no backticks.

Email:
{email_body}

Return exactly this format:
{{
    "name": "Full name",
    "email": "email address",
    "skills": "comma separated skills",
    "experience": "years of experience summary"
}}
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
        cv_data = json.loads(raw)
    except json.JSONDecodeError:
        print(f"❌ JSON parse failed: {raw}")
        cv_data = {
            "name": "Unknown",
            "email": "",
            "skills": raw,
            "experience": ""
        }

    print(f"📄 CV extracted: {cv_data.get('name', 'Unknown')}")
    
    # Save to Airtable
    save_cv(cv_data, email_body)

    return {"cv_data": cv_data}