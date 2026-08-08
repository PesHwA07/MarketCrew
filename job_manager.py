import uuid
import threading
import time
import logging
import re
from typing import Dict, Any

logger = logging.getLogger(__name__)

# Global in-memory job store
# Structure: { job_id: {"status": "running"|"done"|"error", "current_step": str, "pdf_file_1": str, "pdf_file_2": str, "error": str} }
jobs: Dict[str, Dict[str, Any]] = {}

def start_job(data: dict) -> str:
    """
    Creates a new job and starts the background execution.
    Returns the job_id.
    """
    job_id = str(uuid.uuid4())
    jobs[job_id] = {
        "status": "running",
        "current_step": "Initializing job...",
        "pdf_file_1": None,
        "pdf_file_2": None,
        "error": None
    }
    
    # Start the job in a background thread
    thread = threading.Thread(target=_run_job_async, args=(job_id, data))
    thread.daemon = True
    thread.start()
    
    return job_id

def get_job_status(job_id: str) -> dict:
    """Returns the status of a given job_id."""
    return jobs.get(job_id, {"status": "error", "error": "Job not found"})

def _run_job_async(job_id: str, data: dict):
    """
    The background task that runs the crew.
    """
    try:
        from crew.crew_runner import run_marketing_crew
        from utils.pdf_generator import create_pdf
        
        def step_updater(step_name: str):
            jobs[job_id]["current_step"] = step_name
            logger.info(f"Job {job_id} step: {step_name}")
            
        analysis_html, strategy_html = run_marketing_crew(job_id, data, step_callback=step_updater)
        
        step_updater("Generating PDFs...")
        
        brand = data.get('brand_name', 'Brand')
        # Sanitize brand name for safe file paths
        brand = re.sub(r'[^a-zA-Z0-9_\-]', '_', brand)
        pdf_1_name = f"{brand}_Analysis.pdf"
        pdf_2_name = f"{brand}_Strategy.pdf"
        
        # Strip simple HTML from raw markdown output to feed into reportlab (Reportlab needs plain text or specific XML)
        # Note: Reportlab SimpleDocTemplate can handle some basic HTML if passed to Paragraph, 
        # but our output contains <b> and <br/> which Paragraph handles natively!
        # We will pass it exactly as is, just substituting <br/> with \n if create_pdf splits by \n.
        # Looking at create_pdf, it splits by '\n'. Let's ensure <br/> becomes \n so it formats properly.
        analysis_clean = analysis_html.replace("<br/>", "\n").replace("<br>", "\n").replace("<br />", "\n")
        strategy_clean = strategy_html.replace("<br/>", "\n").replace("<br>", "\n").replace("<br />", "\n")
        
        create_pdf(pdf_1_name, analysis_clean, f"{data.get('brand_name', 'Brand')} - Market Analysis")
        create_pdf(pdf_2_name, strategy_clean, f"{data.get('brand_name', 'Brand')} - Strategy Playbook")
        
        jobs[job_id]["pdf_file_1"] = pdf_1_name
        jobs[job_id]["pdf_file_2"] = pdf_2_name
        
        jobs[job_id]["status"] = "done"
        jobs[job_id]["current_step"] = "Complete"
        
    except Exception as e:
        logger.error(f"Job {job_id} failed: {e}")
        jobs[job_id]["status"] = "error"
        jobs[job_id]["error"] = str(e)

# Asynchronous job processing queue

