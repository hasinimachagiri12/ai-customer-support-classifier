import streamlit as st
import json
from google import genai
from google.genai import types
from prompts import SYSTEM_INSTRUCTION, CLASSIFICATION_PROMPT_TEMPLATE, ClassificationResult

# Page Layout configuration
st.set_page_config(page_title="AI Support Classifier", page_icon="🤖", layout="wide")

st.title("🤖 Prompt-Driven Customer Support Classifier")
st.caption("Engineered with Gemini 2.5 Flash using Structured Outputs and Few-Shot Prompting.")

# Sidebar for API Key Management
st.sidebar.header("API Configuration")
api_key = st.sidebar.text_input("Enter your Gemini API Key:", type="password")
st.sidebar.markdown("[Get a Gemini API Key here](https://aistudio.google.com/)")

# Initialize Gemini Client if API key is provided
client = None
if api_key:
    client = genai.Client(api_key=api_key)
else:
    st.warning("⚠️ Please enter your Gemini API Key in the sidebar to run the application.")

# Main Interface Layout
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("📥 Incoming Ticket")
    sample_ticket = st.selectbox(
        "Load a sample ticket scenario:",
        [
            "Custom text...",
            "My account says active but I still can't access premium features. Help!",
            "Your tool saved our team 5 hours this week! Love the new UI update.",
            "I need to update my credit card details before the next billing cycle."
        ]
    )
    
    if sample_ticket == "Custom text...":
        user_input = st.text_area("Paste customer message here:", height=200, placeholder="Type customer email...")
    else:
        user_input = st.text_area("Paste customer message here:", value=sample_ticket, height=200)

    analyze_button = st.button("Process & Classify Ticket", type="primary", disabled=(not client or not user_input))

with col2:
    st.subheader("📊 AI Analysis & Output")
    
    if analyze_button and client and user_input:
        with st.spinner("Analyzing with Gemini..."):
            try:
                # Format the engineered prompt with the user's ticket input
                formatted_prompt = CLASSIFICATION_PROMPT_TEMPLATE.format(customer_ticket=user_input)
                
                # Make the API call requesting a strictly structured JSON output mapping to our Pydantic class
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=formatted_prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_INSTRUCTION,
                        response_mime_type="application/json",
                        response_schema=ClassificationResult,
                        temperature=0.1, # Low temperature for reliable execution
                    ),
                )
                
                # Parse out the JSON result
                result = json.loads(response.text)
                
                # Display Metrics and Results cleanly
                m_col1, m_col2, m_col3 = st.columns(3)
                m_col1.metric("Category", result.get("category"))
                m_col2.metric("Sentiment", result.get("sentiment"))
                m_col3.metric("Urgency Level", result.get("urgency"))
                
                st.markdown("---")
                st.markdown("### 📝 Suggested Reply Template:")
                st.info(result.get("suggested_reply"))
                
                with st.expander("View Raw JSON Payload"):
                    st.json(result)
                    
            except Exception as e:
                st.error(f"An error occurred: {e}")
    else:
        st.info("Fill out the ticket text and click 'Process & Classify Ticket' to view metrics.")