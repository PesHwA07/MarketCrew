# Project: Marketing Intelligence System → CrewAI Multi-Agent Rebuild
*Rebuilding the existing Flask "Marketing Intelligence System" pipeline as a CrewAI role-based
multi-agent system, with an async job + live progress UX (Option B).*

## Why this project

The Marketing Intelligence System already works: a Flask form collects brand/business details,
a linear Python function searches the web, classifies the business, and calls Groq twice to
produce an Analysis report and a Strategy report as PDFs. It's a real, shipped tool — but
internally it's one long function with an if/elif ladder and two prompt variants.

This rebuild has two goals:
1. **Learn CrewAI's role/goal/backstory abstraction** hands-on, by rebuilding real logic you
   already understand — rather than a small throwaway toy project. This is the same learning
   goal that was originally scoped as a standalone "Support Ticket Triage Crew" project; that
   plan has been folded into this one instead of being built separately.
2. **Upgrade the UX** from a single "submit and wait" blocking request to an async job with
   live step-by-step progress, since a 4-agent crew will take noticeably longer than the
   current single Groq call, and a blank spinner past ~15-30 seconds reads as broken.

---

## Current architecture (as-is)

```
Form submit (blocking request)
   → fetch_targeted_intel()       [DuckDuckGo web search]
   → determine_archetype()        [if/elif business classification]
   → get_financial_guardrails()   [if/elif margin/CAC benchmarks]
   → generate_deep_report(..., "analysis")   [Groq call #1]
   → generate_deep_report(..., "strategy")   [Groq call #2]
   → create_pdf() x2               [ReportLab]
   → render success.html with download links
```

## Target architecture (to-be)

```
Form submit
   → POST /submit  → creates a job_id, kicks off Crew run in background, returns job_id immediately
   → Frontend polls GET /status/<job_id>  → shows live step ("Researching market...", etc.)
   → Crew runs sequentially:
        Market Intel Agent      (web research: market trends, competitor complaints, tactics)
        Financial Analyst Agent (business archetype + financial benchmarks)
        Market Analyst Agent    (Analysis report — SWOT, brand health, competitive landscape)
        Strategy Agent          (Strategy report — depends on Market Analyst's output)
   → On completion: create_pdf() x2 (stays plain Python, not an agent)
   → Frontend polling detects "done" → shows download links (same success.html downloads)
```

---

## Agent design

| Agent | Role | Goal | Inputs | Output |
|---|---|---|---|---|
| **Market Intel Agent** | Researcher | Pull current market trends, competitor complaints, and winning tactics for the brand's industry/location | Industry, location, competitors (form data) | Structured web intel summary |
| **Financial Analyst Agent** | Financial analyst | Classify business archetype and attach realistic margin/CAC/churn benchmarks | Product type, industry, business stage | Archetype + benchmark string |
| **Market Analyst Agent** | Market Research Analyst persona | Produce the Analysis report (market scope, brand status, competitive analysis, SWOT) | Market Intel output + Financial Analyst output + form data | Analysis report content (HTML) |
| **Strategy Agent** | Chief Strategy Officer persona | Produce the Strategy report (opportunities, brand/marketing/channel strategy, execution plan) | Market Analyst's output + form data | Strategy report content (HTML) |

Sequential task dependencies: Market Intel + Financial Analyst run first (can run in parallel
with each other), then Market Analyst, then Strategy Agent (needs Market Analyst's findings —
mirrors the current code, where the strategy prompt implicitly assumes the analysis already
happened).

PDF generation (`create_pdf`) stays plain Python — it's a formatting step, not agent reasoning.

---

## Day-by-day plan

### Day 1 — Backend job infrastructure
- [ ] Add a simple in-memory (or file-based, for simplicity) job store: `{job_id: {status, current_step, result_files}}`
- [ ] Change `/submit` to: validate form → create job_id → kick off crew run in a background
      thread (or `concurrent.futures`) → return `{job_id}` immediately instead of rendering
      `success.html` directly
- [ ] Add `GET /status/<job_id>` endpoint returning `{status: "running"|"done"|"error", current_step, pdf_file_1, pdf_file_2}`

**Milestone:** submitting the form returns instantly with a job_id; polling status shows "running".

### Day 2 — CrewAI agents: research + financial analysis
- [ ] `pip install crewai crewai-tools`
- [ ] Wire CrewAI to Groq the same way as the existing `groq` client (LiteLLM-style model string)
- [ ] Define **Market Intel Agent** + task — reuse `fetch_targeted_intel()`'s DuckDuckGo search
      logic as a CrewAI tool the agent calls, rather than a plain Python function
- [ ] Define **Financial Analyst Agent** + task — reframe `determine_archetype()` +
      `get_financial_guardrails()` as agent reasoning instead of an if/elif ladder, so it can
      handle ambiguous/mixed business types instead of falling through to a default

**Milestone:** both agents run standalone against a sample form submission and produce sensible output.

### Day 3 — CrewAI agents: analysis + strategy
- [ ] Define **Market Analyst Agent** + task — port the existing "analysis" prompt structure
      (Market Scope, Brand Status, Competitive Analysis, SWOT) as this agent's task description,
      keeping the "anti-echo" instruction (diagnose, don't repeat client data)
- [ ] Define **Strategy Agent** + task — port the existing "strategy" prompt (Opportunities,
      Comprehensive Strategy, Execution Plan), explicitly dependent on Market Analyst's output
- [ ] Wire all four agents into a single `Crew` with sequential task dependencies
- [ ] Hook crew step transitions into the job store's `current_step` field, so `/status` can
      report "Researching market...", "Analyzing financials...", "Writing analysis...",
      "Building strategy..." as the crew progresses

**Milestone:** full crew run end-to-end on one sample submission produces both report contents,
with live step updates visible via polling.

### Day 4 — Frontend polling + progress UI
- [ ] On form submit, JS calls `/submit`, gets `job_id`, then polls `/status/<job_id>` every
      1-2 seconds
- [ ] Replace the current blocking spinner with a step-by-step progress display (checklist or
      progress bar) driven by `current_step` from the status response
- [ ] On `status: "done"`, show the same download links as today's `success.html`
- [ ] On `status: "error"`, show a clear error message instead of hanging

**Milestone:** the full user flow — submit, watch live progress, download PDFs — works end to end.

### Day 5 — Polish + comparison notes
- [ ] Test with a few different business archetypes (SaaS, D2C, service) to confirm the
      Financial Analyst Agent handles them sensibly
- [ ] Update `render.yaml`/deployment config if the background job approach needs changes
      (e.g. worker process, or confirm threading works fine under gunicorn)
- [ ] Write a short comparison note: how did CrewAI's role/goal abstraction feel versus
      explicit graph-based frameworks, now that it's applied to a real, previously-shipped
      pipeline rather than a toy example
- [ ] Update the repo README to describe the new multi-agent architecture

**Milestone:** rebuilt, deployed, and documented — a genuine "shipped multi-agent product"
story, not just a demo.

---

## What NOT to add (keep scope sane)

- No new vector store or embeddings — the web search + prompt injection pattern from the
  current app is sufficient
- No new LLM provider — keep using Groq, same as today
- No full job queue system (Celery/Redis) unless the simple background-thread approach proves
  genuinely insufficient — start simple, upgrade only if needed

## Resume line this produces

> "Rebuilt a market research and strategy report generator as a CrewAI multi-agent system
> (research → financial analysis → market analysis → strategy agents), with an async job
> pipeline and live progress UI replacing a blocking single-request flow."
