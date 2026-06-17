# Prompt-Driven AI Customer Support Classifier

An enterprise-ready AI tool that accepts incoming support tickets, determines user sentiment, flags urgency, classifies the query into business categories, and drafts a contextual, empathetic response template. 

This project demonstrates advanced **Prompt Engineering techniques** paired with structured programmatic schemas to build predictable, reliable software tools on top of LLMs.

## 🚀 Core Features
- **Few-Shot Prompting:** Pre-loaded prompt patterns ensure high-accuracy labeling.
- **Structured JSON Outputs:** Implements Pydantic schema guardrails to enforce strict API responses.
- **UI Dashboard:** Built with Streamlit to display triage metrics (`Category`, `Sentiment`, `Urgency`) alongside draft text.

## 🛠️ Technical Architecture
- **Language Model:** Google Gemini 2.5 Flash
- **Framework:** Streamlit UI, Google GenAI Python SDK
- **Prompt Strategies:** System Instructions, Few-Shot Demonstrations, Delimiter-Isolated Contexts, Temperature Control ($0.1$).

## ⚙️ Setup and Installation

1. Clone this repository:
```bash
git clone [https://github.com/hasinimachagiri12/ai-customer-support-classifier.git](https://github.com/hasinimachagiri12/ai-customer-support-classifier.git)
cd ai-customer-support-classifier
