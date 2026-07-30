from crewai import Crew, Process
import logging

from .agents import (
    create_market_intel_agent, 
    create_financial_analyst_agent,
    create_market_analyst_agent,
    create_strategy_agent
)
from .tasks import (
    create_market_intel_task,
    create_financial_analysis_task,
    create_analysis_task,
    create_strategy_task
)

logger = logging.getLogger(__name__)

def run_marketing_crew(job_id: str, data: dict, step_callback=None):
    """
    Assembles agents and tasks into a Crew and executes them.
    step_callback(step_name: str) can be used to update job status.
    Returns: (analysis_html, strategy_html)
    """
    logger.info(f"Initializing Crew for job {job_id}")
    
    if step_callback:
        step_callback("Initializing Crew Agents...")
        
    # 1. Create Agents
    intel_agent = create_market_intel_agent()
    finance_agent = create_financial_analyst_agent()
    analyst_agent = create_market_analyst_agent()
    strategy_agent = create_strategy_agent()
    
    # 2. Create Tasks
    intel_task = create_market_intel_task(intel_agent, data)
    finance_task = create_financial_analysis_task(finance_agent, data)
    analysis_task = create_analysis_task(analyst_agent, data)
    strategy_task = create_strategy_task(strategy_agent, data)
    
    # 3. Assemble Crew
    crew = Crew(
        agents=[intel_agent, finance_agent, analyst_agent, strategy_agent],
        tasks=[intel_task, finance_task, analysis_task, strategy_task],
        process=Process.sequential,
        verbose=True,
    )
    
    if step_callback:
        step_callback("Executing Sequential Crew Pipeline (Intel -> Finance -> Analysis -> Strategy)...")
        
    # Kickoff the crew
    try:
        crew_output = crew.kickoff()
    except Exception as e:
        logger.error(f"CrewAI execution failed: {e}")
        if step_callback:
            step_callback(f"Error: {e}")
        return f"<h3>Error in Analysis</h3><p>{e}</p>", f"<h3>Error in Strategy</h3><p>{e}</p>"
    
    if step_callback:
        step_callback("Crew execution completed. Formatting outputs...")
        
    # In a sequential crew, we can access the outputs of specific tasks:
    analysis_html = analysis_task.output.raw if analysis_task.output else ""
    strategy_html = strategy_task.output.raw if strategy_task.output else ""
    
    if not analysis_html or not strategy_html:
        logger.warning("Task outputs not fully populated. Falling back to full crew output.")
        # Fallback if the tasks somehow didn't store raw output
        # We will just split the raw crew output in half as a last resort, but usually task.output is fine.
        analysis_html = analysis_html or str(crew_output)
        strategy_html = strategy_html or "Strategy output not found separately."
    
    return analysis_html, strategy_html
