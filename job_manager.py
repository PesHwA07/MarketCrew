import uuid
import threading
import time
import logging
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
    For Day 1, we will just mock the steps. 
    This will be replaced by actual crew_runner logic in Day 2 & 3.
    """
    try:
        jobs[job_id]["current_step"] = "Gathering Market Intel..."
        time.sleep(2) # Mock delay
        
        jobs[job_id]["current_step"] = "Analyzing Financials..."
        time.sleep(2) # Mock delay
        
        jobs[job_id]["current_step"] = "Writing Analysis Report..."
        time.sleep(2) # Mock delay
        
        jobs[job_id]["current_step"] = "Building Strategy Playbook..."
        time.sleep(2) # Mock delay
        
        # Mock pdf creation output for Day 1
        jobs[job_id]["current_step"] = "Generating PDFs..."
        time.sleep(1)
        
        # Simulate finished state
        jobs[job_id]["pdf_file_1"] = f"{data.get('brand_name', 'Brand')}_Analysis.pdf".replace(" ", "_")
        jobs[job_id]["pdf_file_2"] = f"{data.get('brand_name', 'Brand')}_Strategy.pdf".replace(" ", "_")
        
        jobs[job_id]["status"] = "done"
        jobs[job_id]["current_step"] = "Complete"
        
    except Exception as e:
        logger.error(f"Job {job_id} failed: {e}")
        jobs[job_id]["status"] = "error"
        jobs[job_id]["error"] = str(e)
