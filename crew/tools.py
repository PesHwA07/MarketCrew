from crewai.tools import tool
from duckduckgo_search import DDGS
import time
import random
import logging

logger = logging.getLogger(__name__)

def safe_search(query, max_retries=3):
    wait_time = 2
    for attempt in range(max_retries):
        try:
            time.sleep(random.uniform(1.0, 3.0))
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=6, backend="html"))
                if results: return results
        except Exception as e:
            logger.warning(f"⚠️ Search Hiccup: {e}")
            time.sleep(wait_time)
            wait_time *= 2
    return []

@tool("Targeted Market Search")
def fetch_targeted_intel(industry: str, location: str, competitors: str) -> str:
    """
    Fetches targeted market intelligence from the web.
    Args:
        industry: The industry of the business.
        location: The location of the business.
        competitors: A string of competitors.
    Returns:
        A formatted string containing market landscape, financials, competitor complaints, and winning tactics.
    """
    q1 = f"{industry} market size trends innovations financial costs {location} 2026"
    q2 = f"{competitors} complaints reviews issues site:reddit.com OR site:trustpilot.com"
    q3 = f"{industry} best marketing campaigns growth hacks case study {location}"
    
    r1 = safe_search(q1)
    r2 = safe_search(q2)
    r3 = safe_search(q3)
    
    blob1 = "\n".join([f"- {r.get('body', '')[:400]}..." for r in r1 if isinstance(r, dict)])
    blob2 = "\n".join([f"- {r.get('body', '')[:400]}..." for r in r2 if isinstance(r, dict)])
    blob3 = "\n".join([f"- {r.get('body', '')[:400]}..." for r in r3 if isinstance(r, dict)])
    
    context_buffer = []
    context_buffer.append(f"=== MARKET & FINANCIAL DATA ===\n{blob1}")
    context_buffer.append(f"=== COMPETITOR COMPLAINTS ===\n{blob2}")
    context_buffer.append(f"=== WINNING TACTICS ===\n{blob3}")

    return "\n\n".join(context_buffer)
