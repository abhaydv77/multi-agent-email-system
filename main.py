from graph.builder import build_graph
from tools.gmail import fetch_unread_emails, mark_as_read

# Build the compiled graph once
graph = build_graph()

def process_emails():
    print("📬 Fetching unread emails from Gmail...")
    emails = fetch_unread_emails(max_results=10)

    if not emails:
        print("✅ No unread emails found.")
        return

    print(f"📧 Found {len(emails)} unread email(s). Processing...\n")

    for email in emails:
        print(f"--- Processing: {email['subject']} (from {email['sender']}) ---")

        # Run through LangGraph
        result = graph.invoke({
            "email_body":     email["body"],
            "category":       None,
            "cv_data":        None,
            "complaint_data": None,
            "idea_data":      None,
            "summary":        None,
        })

        print(f"    Category : {result['category']}")
        print(f"    Saved ✅")

        # Mark email as read so it won't be processed again
        mark_as_read(email["id"])
        print()

    print("🎉 All emails processed!")


if __name__ == "__main__":
    process_emails()