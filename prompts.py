from pydantic import BaseModel, Field

# Define the structured output format using Pydantic
class ClassificationResult(BaseModel):
    category: str = Field(description="Must be exactly one of: Billing, Technical, Feedback, or General Inquiry.")
    sentiment: str = Field(description="Must be exactly one of: Positive, Neutral, or Negative.")
    urgency: str = Field(description="Must be exactly one of: High, Medium, or Low.")
    suggested_reply: str = Field(description="A professional, empathetic response addressing the customer's specific issue.")

# System Instructions to set the AI's persona and constraints
SYSTEM_INSTRUCTION = """
You are an expert customer operations AI. Your job is to analyze incoming customer support emails, classify them, evaluate sentiment, determine urgency, and draft a professional reply.
"""

# Few-Shot Prompting Template to guide the AI's behavior
CLASSIFICATION_PROMPT_TEMPLATE = """
Analyze the following customer support ticket.

### Guidelines:
1. Categorize the ticket strictly into Billing, Technical, Feedback, or General Inquiry.
2. Evaluate the customer's sentiment (Positive, Neutral, Negative).
3. Assign an urgency level (High, Medium, Low). High urgency is for broken systems or billing complaints.
4. Draft a helpful, concise, and empathetic reply.

### Examples:
Ticket: "Hey, I was charged twice for my subscription this month. Please refund me immediately!"
Output: {{
    "category": "Billing",
    "sentiment": "Negative",
    "urgency": "High",
    "suggested_reply": "Hello, thank you for reaching out. We apologize for the double charge. I have escalated this to our billing team to process your refund immediately. You should see an update within 24 hours."
}}

Ticket: "The app keeps crashing whenever I try to upload my profile picture. I am using an iPhone 13."
Output: {{
    "category": "Technical",
    "sentiment": "Negative",
    "urgency": "Medium",
    "suggested_reply": "Hello, thank you for bringing this to our attention. We apologize for the app crashing. Please try clearing your app cache or reinstalling the application. If the problem persists, our technical team is ready to investigate further."
}}

### Current Ticket to Process:
Ticket: "{customer_ticket}"
"""