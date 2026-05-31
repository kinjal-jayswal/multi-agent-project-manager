# 📋 Multi-Agent Project Manager — JK Data Lab

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Plotly](https://img.shields.io/badge/Plotly-5.20+-3F4F75?style=flat&logo=plotly&logoColor=white)](https://plotly.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat)](LICENSE)
[![Author](https://img.shields.io/badge/JK%20Data%20Lab-www.jkdatalab.com-00FFD4?style=flat)](https://www.jkdatalab.com)

> 5 AI agents collaborate — Planner, Task Assigner, Progress Tracker, Risk Analyzer, and Report Generator — to manage any data/AI project from start to finish.

---

## What It Does

- **Planner agent** breaks the project into phases based on type (AI Chatbot, ML Model, Dashboard, Automation)
- **Task Assigner agent** distributes phases across team members with story-point estimates
- **Progress Tracker agent** computes overall completion, budget utilisation, and per-phase status
- **Risk Analyzer agent** surfaces scope, data, team, and integration risks with mitigation strategies
- **Report Generator agent** produces a downloadable Markdown status report with executive summary

---

## Architecture

```
app.py
├── generate_project(name, type, duration, team_size)
│     └── returns DataFrame: Phase | Start | End | Progress | Status | Assignee | Story Points
├── generate_risks(project_type)
│     └── returns list of risk dicts: Risk | Probability | Impact | Mitigation
└── Streamlit UI
      ├── Sidebar — project settings (name, type, client, duration, team size, budget)
      ├── KPI metrics row (progress %, done/in-progress/todo counts, budget used)
      └── Tabs
            ├── 📋 Task Board   — colour-coded phase cards
            ├── 📊 Gantt Chart  — Plotly timeline
            ├── ⚠️ Risk Register — risk cards with probability/impact
            ├── 📈 Progress     — bar chart per phase
            └── 📄 Report       — Markdown report + download button
```

---

## Quick Start

### 1. Clone & install

```bash
git clone <repo-url>
cd 10_multi_agent_project_manager

# Create and activate virtual environment
python -m venv venv

# Windows
.\venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Run

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## Configuration

No `.env` file required. All settings are controlled via the Streamlit sidebar at runtime:

| Setting | Default | Description |
|---------|---------|-------------|
| Project Name | AI Chatbot for TechCorp | Free-text project identifier |
| Project Type | AI Chatbot | Drives phase list: AI Chatbot / ML Model / Dashboard / Automation |
| Client | TechCorp USA | Client name shown in the report |
| Duration (days) | 30 | 14–90 days; controls phase date distribution |
| Team Size | 3 | 1–8 members; tasks assigned round-robin |
| Budget ($) | 5 000 | Used to compute budget utilisation metric |

---

## Project Structure

```
10_multi_agent_project_manager/
├── app.py              # All application logic and Streamlit UI
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── venv/               # Local virtual environment (not committed)
```

---

## Requirements

| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | >=1.35.0 | Web UI framework |
| pandas | >=2.2.0 | Task DataFrame management |
| numpy | >=1.26.0 | Numerical utilities |
| plotly | >=5.20.0 | Gantt chart and progress bar chart |

---

## Agent Details

| Agent | Role |
|-------|------|
| 📋 Planner | Generates phase breakdown for the selected project type |
| 👥 Task Assigner | Maps phases to team members with story-point estimates |
| 📊 Progress Tracker | Aggregates completion %, budget spend, and status counts |
| ⚠️ Risk Analyzer | Identifies scope/data/team/integration risks with mitigations |
| 📄 Report Generator | Assembles executive summary and emits a downloadable `.md` report |

---

## License

MIT © [Kinjal Jayswal — JK Data Lab](https://www.jkdatalab.com)

---

<div align="center">
Built with ❤️ by <strong><a href="https://www.jkdatalab.com">JK Data Lab</a></strong><br>
📧 kinjal@jkdatalab.com &nbsp;|&nbsp; 🌐 www.jkdatalab.com
</div>
