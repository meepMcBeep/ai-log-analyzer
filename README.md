# AI Log Analyzer (Root Cause Assistant)

A lightweight AI-assisted tool for parsing application logs, identifying anomalies, and suggesting likely root causes.

## Overview

This project is an early-stage prototype designed to:
- Ingest raw log files
- Identify errors and warnings
- Highlight suspicious patterns
- Provide structured summaries of incidents
- Evolve toward AI-assisted root cause analysis

The goal is to build a practical, extensible system that mirrors real-world incident investigation workflows.

---

## Current Capabilities (v0)

- Load and parse plain-text log files
- Count and surface ERROR and WARN events
- Extract and display high-signal log lines
- Provide a structured summary of findings

---

## Project Structure

ai-log-analyzer/
├── sample_logs/        # Example log files
│   └── app.log
├── src/
│   ├── main.py        # Entry point
│   ├── loader.py      # Log file ingestion
│   ├── analyzer.py    # Basic analysis logic
├── README.md
├── requirements.txt
└── .gitignore

---

## Getting Started

### Prerequisites

- Python 3.9+

### Run the analyzer

python src/main.py sample_logs/app.log

---

## Example Output

=== Log Analysis Summary ===
Total lines: 10
ERROR count: 4
WARN count: 2

Top suspicious lines:
1. ERROR Database connection timeout
2. ERROR Failed to fetch user profile
3. ERROR Upstream service unavailable
4. WARN Response time slow for /api/orders

---

## Roadmap

### Phase 1 (Current)
- Basic parsing and summarization
- Heuristic-based signal extraction

### Phase 2
- Log chunking and pattern grouping
- Improved anomaly detection
- Structured event classification

### Phase 3
- LLM integration for:
  - Root cause hypotheses
  - Incident summarization
  - Suggested remediation steps

### Phase 4
- CLI improvements or lightweight API
- Support for multiple log formats
- Optional UI or dashboard

---

## Design Philosophy

- Start simple, iterate quickly
- Prioritize real-world usefulness over complexity
- Build observable, testable steps
- Avoid premature abstraction

---

## Future Direction

This project is intended to evolve toward:
- AI-assisted incident response workflows
- Cross-log correlation and pattern detection
- Integration with observability platforms

---

## Author

Built as part of an applied AI learning and deployment project.
