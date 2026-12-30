
from app.classifier import TicketClassifier


classifier = TicketClassifier()

analysis = classifier.analyze_ticket(
    subject="VPN connection issue",
    description=(
        "I cannot connect to the company VPN. "
        "It keeps showing a connection timeout. "
        "I need access to company files."
    )
)

print("\nAI TICKET ANALYSIS")
print("==================")

print("Category:", analysis.category.value)
print("Suggested Priority:", analysis.suggested_priority.value)
print("Summary:", analysis.summary)
print("Confidence:", analysis.confidence)
print("Human Review:", analysis.needs_human_review)
print("Rationale:", analysis.rationale)
