from crewai import Agent
from langchain_groq import ChatGroq
from .tools import fetch_targeted_intel

def get_llm():
    # Relies on GROQ_API_KEY being set in the environment
    return ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0.4, max_tokens=6500)

def create_market_intel_agent():
    return Agent(
        role='Market Researcher',
        goal="Pull current market trends, competitor complaints, and winning tactics for the brand's industry/location",
        backstory=(
            "You are an expert web researcher. You have a deep understanding of how to find highly "
            "relevant, actionable data about market trends, competitor flaws, and winning marketing tactics "
            "by using targeted web searches. You leave no stone unturned."
        ),
        tools=[fetch_targeted_intel],
        llm=get_llm(),
        verbose=True
    )

def create_financial_analyst_agent():
    return Agent(
        role='Financial Analyst',
        goal="Classify the business archetype and determine realistic margin, CAC, and churn benchmarks.",
        backstory=(
            "An elite financial analyst specializing in business models. You are adept at identifying whether a "
            "business is a SERVICE_BIZ, SAAS_TECH, D2C_CONSUMABLE, FASHION_RETAIL, or GENERAL_RETAIL, "
            "and outlining the exact financial guardrails (Gross Margin, Net Margin, CAC, Churn) they should follow."
        ),
        llm=get_llm(),
        verbose=True
    )
