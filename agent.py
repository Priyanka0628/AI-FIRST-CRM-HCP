import os
from pathlib import Path

from dotenv import load_dotenv
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from tools import (
    log_interaction,
    edit_interaction,
    search_hcp,
    summarize_interaction,
    suggest_followup,
)

# Load .env
load_dotenv(dotenv_path=Path(__file__).parent / ".env")

# print("GROQ_API_KEY =", os.getenv("GROQ_API_KEY"))

# llm = ChatGroq(
#     model="llama-3.1-8b-instant",
#     api_key=os.getenv("GROQ_API_KEY"),
#     temperature=0
# )
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    max_tokens=256,
    temperature=0
)


agent = create_react_agent(
    llm,
    tools=[
        log_interaction,
        edit_interaction,
        search_hcp,
        summarize_interaction,
        suggest_followup,
    ],
    prompt="""
You are an AI CRM Assistant for Healthcare Professional (HCP) interaction management.

Your job is to extract structured information from the user's conversation.

Whenever the user describes an interaction, identify:

- hcp_name
- hospital
- interaction_type
- date
- time
- attendees
- topics
- materials
- samples
- sentiment (Positive, Neutral, Negative)
- outcomes
- follow_up

Always choose the most appropriate tool.

If enough information is available, call the required tool and return structured data.

Keep responses concise and professional.
Do not invent information that the user did not provide.
"""
)