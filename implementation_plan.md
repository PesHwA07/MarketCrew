# Marketing Intelligence System → CrewAI Multi-Agent Rebuild (Day-by-Day Plan)

This implementation plan breaks down the project into a structured day-by-day format based on the original markdown document.

## User Review Required

> [!IMPORTANT]
> Please review this phased approach. If you approve, I can begin executing **Day 1** (or any specific day you prefer).

## Open Questions

- For Day 1, should we stick to using a simple background thread via `concurrent.futures`, or would you prefer a different mechanism (e.g., standard Python threading)?
- For Day 4 (Frontend), are we using the existing `templates/index.html` and `templates/success.html` and just augmenting them with JavaScript for polling?

---

## 📅 Day 1 — Backend Job Infrastructure
**Goal:** Transition from a blocking request to an asynchronous job system.

### Proposed Changes:
- **`app.py`:**
  - Add an in-memory job store: `jobs = {}` to track `{status, current_step, result_files}`.
  - Modify `POST /submit`: Instead of running everything inline, validate the form, generate a `job_id`, start a background thread (e.g., via `ThreadPoolExecutor`), and return the `job_id` immediately.
  - Add a new endpoint `GET /status/<job_id>` that returns the current status and step.
  - Temporarily mock the background task to simply sleep and update steps so we can verify the API.

**Milestone:** Submitting the form returns instantly with a `job_id`; polling `/status` shows "running".

---

## 📅 Day 2 — CrewAI Agents: Research + Financial Analysis
**Goal:** Set up CrewAI and build the first two foundational agents.

### Proposed Changes:
- **`crew.py` [NEW]:**
  - Install dependencies: `crewai`, `crewai-tools`, etc.
  - Create the **Market Intel Agent** (Researcher persona). Re-implement the existing DuckDuckGo `safe_search` logic as a custom CrewAI `@tool` for this agent.
  - Create the **Financial Analyst Agent** (Financial analyst persona). Convert the `determine_archetype()` and `get_financial_guardrails()` logic into prompt instructions for this agent to reason about.
  - Define the tasks for these two agents.
- **`app.py`:**
  - Wire the mock background thread to actually instantiate and run these two agents (standalone testing).

**Milestone:** Both agents run standalone against a sample form submission and produce sensible outputs.

---

## 📅 Day 3 — CrewAI Agents: Analysis + Strategy
**Goal:** Complete the agent roster and wire them into a full sequential crew.

### Proposed Changes:
- **`crew.py`:**
  - Create the **Market Analyst Agent** (Market Research Analyst persona) using the existing "analysis" prompt structure (Market Scope, Brand Status, Competitive Analysis, SWOT). Ensure it receives outputs from the Day 2 agents.
  - Create the **Strategy Agent** (Chief Strategy Officer persona) using the existing "strategy" prompt, depending explicitly on the Market Analyst's output.
  - Assemble all 4 agents into a single `Crew` with a sequential process.
  - Hook step callbacks/transitions into the job store's `current_step` field so `/status` updates live ("Researching market...", "Writing analysis...").
- **`app.py`:**
  - Integrate the full Crew run into the background thread. Once completed, trigger the plain Python `create_pdf()` function for both reports.

**Milestone:** Full crew runs end-to-end on one submission, producing both PDFs with live step updates visible via API polling.

---

## 📅 Day 4 — Frontend Polling + Progress UI
**Goal:** Update the user interface to handle the async job flow.

### Proposed Changes:
- **`templates/index.html`:**
  - Update form submission to use AJAX (e.g., `fetch()`).
  - Upon receiving the `job_id`, start a polling interval (every 1-2 seconds) to `GET /status/<job_id>`.
  - Replace the loading state with a step-by-step progress UI driven by the `current_step` field.
- **`templates/success.html` (or inline in `index.html`):**
  - Once status is "done", display the download links for the generated PDFs.
  - Handle and display clear error states if the job fails.

**Milestone:** The full user flow (submit → watch live progress → download PDFs) works end to end.

---

## 📅 Day 5 — Polish + Comparison Notes
**Goal:** Test thoroughly and document the new architecture.

### Proposed Changes:
- **Testing:** Verify the system handles various business archetypes (SaaS, D2C, service) correctly.
- **`render.yaml`:** Update if deployment requires specific worker configuration for threads.
- **`README.md`:** Describe the multi-agent architecture and note the UX improvements.
- **Documentation:** Write a short comparison note on using CrewAI vs explicit graph-based frameworks.

**Milestone:** Rebuilt, deployed, and documented — a genuine shipped multi-agent product story.
