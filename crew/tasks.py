from crewai import Task

def create_market_intel_task(agent, data):
    return Task(
        description=(
            f"Conduct targeted web research for the following brand.\n"
            f"Brand Name: {data.get('brand_name', 'Unknown')}\n"
            f"Industry: {data.get('industry', 'General')}\n"
            f"Location: {data.get('location', 'Global')}\n"
            f"Competitors: {data.get('competitors', 'None specified')}\n\n"
            f"Use the 'Targeted Market Search' tool to gather intelligence on this industry, location, and competitors."
        ),
        expected_output="A comprehensive text summary containing market and financial data, competitor complaints, and winning tactics.",
        agent=agent
    )

def create_financial_analysis_task(agent, data):
    return Task(
        description=(
            f"Analyze the following business details to classify its archetype and determine financial benchmarks.\n"
            f"Product Type: {data.get('product_type', 'Physical')}\n"
            f"Industry: {data.get('industry', 'General')}\n"
            f"Business Stage: {data.get('business_stage', 'Unknown')}\n\n"
            f"Determine if the business is a SERVICE_BIZ, SAAS_TECH, D2C_CONSUMABLE, FASHION_RETAIL, or GENERAL_RETAIL. "
            f"Then, clearly provide the archetype and the associated realistic financial benchmarks (Target Gross Margin, CAC limits, etc.)."
        ),
        expected_output="A clear statement of the Business Archetype and the corresponding financial benchmarks.",
        agent=agent
    )

def create_analysis_task(agent, data):
    return Task(
        description=(
            f"Produce an 8/10 Quality 'Market Research & Analysis Dossier'.\n\n"
            f"CRITICAL RULE: DO NOT simply repeat the Client Data. Your job is to ANALYZE the implications of the facts. "
            f"If the client states 'Sales are zero', do not repeat it. Instead, diagnose WHY based on Web Intel.\n"
            f"BAN CORPORATE SPEAK: Do not use phrases like 'Launch targeted campaigns'. Be exact.\n\n"
            f"CONTEXT (Client DNA):\n"
            f"Brand: {data.get('brand_name')} | Industry: {data.get('industry')}\n"
            f"Stage: {data.get('business_stage')}\n"
            f"Product: {data.get('product_desc')}\n"
            f"USP: {data.get('usp')}\n"
            f"Audience: {data.get('customer_type')} | {data.get('income_band')} | {data.get('age_range')}\n"
            f"Pain Points: {data.get('pain_points')}\n"
            f"Triggers: {data.get('buying_triggers')}\n"
            f"Current Status: Winning at {data.get('whats_working')}, Failing at {data.get('whats_not_working')}\n\n"
            f"Use the outputs from the Market Intel Agent and Financial Analyst Agent to write the report.\n\n"
            f"REQUIRED HTML STRUCTURE:\n"
            f"<b>1. CURRENT MARKET SCOPE & LANDSCAPE</b><br/>"
            f"- <b>Category Info & Trends:</b> ...<br/>"
            f"- <b>Financial Costings:</b> ...<br/>"
            f"- <b>Market Reality:</b> ...<br/><br/>"
            f"<b>2. BRAND'S CURRENT STATUS</b><br/>..."
            f"<b>3. COMPETITIVE ANALYSIS</b><br/>..."
            f"<b>4. SWOT ANALYSIS</b><br/>..."
        ),
        expected_output="A strictly formatted HTML string containing the Market Analysis Report following the required structure.",
        agent=agent
    )

def create_strategy_task(agent, data):
    return Task(
        description=(
            f"Produce a customized 'Strategic Execution Playbook'.\n\n"
            f"CRITICAL RULE: Rely on the Market Analysis output. DO NOT repeat basic data.\n"
            f"Brand: {data.get('brand_name')} | Tone: {data.get('brand_personality')}\n\n"
            f"REQUIRED HTML STRUCTURE:\n"
            f"<b>1. MARKET OPPORTUNITIES & GAPS</b><br/>"
            f"- <b>Client vs Competitors:</b> ...<br/>"
            f"- <b>Overcoming the Gap:</b> ...<br/><br/>"
            f"<b>2. COMPREHENSIVE STRATEGY</b><br/>"
            f"- <b>Brand Strategy:</b> ...<br/>"
            f"- <b>Marketing Strategy:</b> ...<br/>"
            f"- <b>Channel Strategy:</b> ...<br/><br/>"
            f"<b>3. EXECUTION PLAN</b><br/>"
            f"- <b>Implementation Steps:</b> ...<br/>"
            f"- <b>Executing Positioning:</b> ...<br/>"
            f"- <b>Target Specifics:</b> ...<br/>"
            f"- <b>Compliance:</b> {data.get('compliance_notes', 'Standard Norms')}<br/>"
        ),
        expected_output="A strictly formatted HTML string containing the Strategy Playbook following the required structure.",
        agent=agent
    )
