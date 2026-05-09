from typing import TypedDict, Optional
 
class EmailState(TypedDict):
    # INPUT 
    email_body: str               # Raw email text fed into the graph
 
    # CLASSIFIER OUTPUT 
    category: Optional[str]       # "cv" | "complaint" | "idea" | "unknown"
 
    # AGENT OUTPUTS 
    cv_data: Optional[dict]       # { name, email, skills, experience }
    complaint_data: Optional[dict]  # { issue, urgency, customer_name }
    idea_data: Optional[dict]     # { title, description, potential }
 
    # FINAL
    summary: Optional[str]        # Digest sent to Slack / CEO
 