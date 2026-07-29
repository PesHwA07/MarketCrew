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
