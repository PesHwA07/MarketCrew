import os
import time
import random
import logging
from flask import Flask, render_template, request, send_from_directory
from dotenv import load_dotenv
from groq import Groq
from duckduckgo_search import DDGS
from flask import jsonify
load_dotenv()

from job_manager import start_job, get_job_status
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv("SECRET_KEY", "agency_internal_tool_v2")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    logger.error("❌ GROQ_API_KEY is missing or not loaded.")
    raise ValueError("GROQ_API_KEY not found in environment variables")

client = Groq(api_key=api_key)

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)


@app.route("/")
def home(): return render_template("index.html")

@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "GET":
        from flask import redirect, url_for
        return redirect(url_for('home'))
        
    data = {k: request.form.get(k, "") for k in request.form}
    data['objectives'] = request.form.getlist("objectives")
    data['age_range'] = ", ".join(request.form.getlist("age_range"))
    data['platforms'] = request.form.getlist("platforms")
    data['availability'] = request.form.getlist("availability")
    
    if data.get('industry') == 'Other':
        data['industry'] = data.get('category_other', 'General')
    data['report_mode'] = data.get('report_mode', 'both')
    
    job_id = start_job(data)
    return jsonify({"job_id": job_id})

@app.route("/status/<job_id>")
def status(job_id):
    return jsonify(get_job_status(job_id))

@app.route("/download/<filename>")
def download_file(filename):
    return send_from_directory(OUTPUT_DIR, filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
