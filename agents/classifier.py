import json
from service.llm import groq_llm, mistral_llm
from graph.states import EmailState



import os
from dotenv import load_dotenv




VALID_CATEGORIES = ["cv", "complaint", "idea", "spam", "other"]



def classify_email(state: EmailState) -> EmailState:
    body = state["email_body"]
    prompt = f"""
You are an email classification AI.

Classify the email into ONE of these categories:
- cv
- complaint
- idea
- spam
- other

Rules:
- "cv" → job applications, CV, hiring related emails
- "complaint" → customer issues, problems, dissatisfaction
- "idea" → suggestions, proposals, new concepts
- "spam" → promotions, ads, irrelevant messages
- "other" → anything that doesn't fit above

Strictly return ONLY the category name. No explanation. No extra text.

Email Body: {body}
"""
    response = groq_llm().invoke(prompt)
    raw = response.content.strip().lower()
    
    print("RAW RESPONSE:", repr(raw))  # remove after debugging

    # Map resume to cv
    if raw == "resume":
        raw = "cv"

    # Direct match first
    if raw in VALID_CATEGORIES:
        category = raw
    else:
        category = "other"  # default

    return {**state, "category": category}
                   
                   