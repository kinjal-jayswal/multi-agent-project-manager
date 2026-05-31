"""Multi-Agent Project Manager — JK Data Lab
Agents collaborate: Planner + Task Assigner + Progress Tracker + Risk Analyzer + Report Generator
Author: Kinjal Jayswal | JK Data Lab | www.jkdatalab.com"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import time
from datetime import datetime, timedelta
import random

st.set_page_config(page_title="Multi-Agent Project Manager | JK Data Lab", page_icon="📋", layout="wide")
st.markdown("""<style>.stApp{background-color:#0A1628;color:#fff}h1,h2,h3{color:#00FFD4}
.task-done{background:#0d2a0d;border-left:3px solid #00ff88;border-radius:8px;padding:8px;margin:3px 0}
.task-progress{background:#1a2a0d;border-left:3px solid #ffd93d;border-radius:8px;padding:8px;margin:3px 0}
.task-todo{background:#0d1f3a;border-left:3px solid #4d9fff;border-radius:8px;padding:8px;margin:3px 0}
.risk-high{background:#2a0d0d;border-left:3px solid #ff4444;border-radius:8px;padding:8px;margin:3px 0}
.risk-med{background:#2a1a0d;border-left:3px solid #ffd93d;border-radius:8px;padding:8px;margin:3px 0}
.stButton>button{background:linear-gradient(135deg,#00FFD4,#00aa88);color:#0A1628;font-weight:bold}</style>""", unsafe_allow_html=True)

def generate_project(name, project_type, duration, team_size):
    random.seed(hash(name))
    phases = {"AI Chatbot": ["Requirements", "Data Collection", "Model Training", "Integration", "Testing", "Deployment"],
               "ML Model": ["Problem Definition", "Data Analysis", "Feature Engineering", "Model Development", "Validation", "Deployment"],
               "Dashboard": ["Requirements", "Data Pipeline", "UI Design", "Development", "Testing", "Launch"],
               "Automation": ["Process Mapping", "Script Development", "Integration", "Testing", "Documentation", "Go-Live"]}
    phase_list = phases.get(project_type, phases["AI Chatbot"])
    start = datetime.now() - timedelta(days=duration//2)
    tasks = []
    for i, phase in enumerate(phase_list):
        phase_start = start + timedelta(days=i * duration // len(phase_list))
        phase_end = start + timedelta(days=(i+1) * duration // len(phase_list))
        progress = max(0, min(100, int(100 - (i * 15) + random.randint(-10, 10))))
        status = "Done" if progress == 100 else "In Progress" if progress > 0 else "To Do"
        assignee = f"Team Member {(i % team_size) + 1}"
        tasks.append({"Phase": phase, "Start": phase_start.strftime("%Y-%m-%d"),
                      "End": phase_end.strftime("%Y-%m-%d"), "Progress": progress,
                      "Status": status, "Assignee": assignee,
                      "Story Points": random.randint(5, 21)})
    return pd.DataFrame(tasks)

def generate_risks(project_type):
    return [
        {"Risk": "Scope Creep", "Probability": "High", "Impact": "High", "Mitigation": "Weekly scope review meetings", "css": "risk-high"},
        {"Risk": "Data Quality Issues", "Probability": "Medium", "Impact": "High", "Mitigation": "Data validation pipeline", "css": "risk-high"},
        {"Risk": "Team Availability", "Probability": "Low", "Impact": "Medium", "Mitigation": "Cross-training team members", "css": "risk-med"},
        {"Risk": "Integration Complexity", "Probability": "Medium", "Impact": "Medium", "Mitigation": "Early integration testing", "css": "risk-med"},
    ]

st.title("📋 Multi-Agent Project Manager")
st.markdown("**5 AI agents collaborate** — Planner, Task Assigner, Progress Tracker, Risk Analyzer, Report Generator")
st.markdown("---")

with st.sidebar:
    st.markdown("### ⚙️ Project Settings")
    project_name = st.text_input("Project Name", value="AI Chatbot for TechCorp")
    project_type = st.selectbox("Project Type", ["AI Chatbot", "ML Model", "Dashboard", "Automation"])
    client = st.text_input("Client", value="TechCorp USA")
    duration = st.slider("Duration (days)", 14, 90, 30)
    team_size = st.slider("Team Size", 1, 8, 3)
    budget = st.number_input("Budget ($)", value=5000, step=500)
    st.markdown("---")
    st.markdown("**Agents:**\n📋 Planner\n👥 Task Assigner\n📊 Progress Tracker\n⚠️ Risk Analyzer\n📄 Report Generator")
    st.markdown("**🌐 [JK Data Lab](https://www.jkdatalab.com)**")

if st.button("🚀 Run Project Management Agents", type="primary"):
    with st.spinner("Agents planning and analyzing project..."):
        time.sleep(1.5)
    tasks_df = generate_project(project_name, project_type, duration, team_size)
    risks = generate_risks(project_type)

    overall_progress = int(tasks_df["Progress"].mean())
    completed = len(tasks_df[tasks_df["Status"] == "Done"])
    in_progress = len(tasks_df[tasks_df["Status"] == "In Progress"])
    todo = len(tasks_df[tasks_df["Status"] == "To Do"])
    spent = int(budget * overall_progress / 100 * random.uniform(0.85, 1.15))

    c1,c2,c3,c4,c5 = st.columns(5)
    c1.metric("Overall Progress", f"{overall_progress}%")
    c2.metric("✅ Done", completed)
    c3.metric("🔄 In Progress", in_progress)
    c4.metric("📋 To Do", todo)
    c5.metric("💰 Budget Used", f"${spent:,}/{budget:,}")

    st.markdown("---")
    tabs = st.tabs(["📋 Task Board", "📊 Gantt Chart", "⚠️ Risk Register", "📈 Progress", "📄 Report"])

    with tabs[0]:
        st.subheader("📋 Task Board")
        for _, task in tasks_df.iterrows():
            css = "task-done" if task["Status"] == "Done" else "task-progress" if task["Status"] == "In Progress" else "task-todo"
            icon = "✅" if task["Status"] == "Done" else "🔄" if task["Status"] == "In Progress" else "📋"
            st.markdown(f'<div class="{css}">{icon} <strong>{task["Phase"]}</strong> | {task["Assignee"]} | Progress: {task["Progress"]}% | {task["Start"]} → {task["End"]}</div>', unsafe_allow_html=True)

    with tabs[1]:
        st.subheader("📊 Gantt Chart")
        fig = px.timeline(tasks_df, x_start="Start", x_end="End", y="Phase", color="Progress",
                         color_continuous_scale="teal", title=f"Project: {project_name}")
        fig.update_layout(paper_bgcolor="#0A1628", plot_bgcolor="#0d1f3a", font=dict(color="white"), height=350)
        st.plotly_chart(fig, use_container_width=True)

    with tabs[2]:
        st.subheader("⚠️ Risk Register")
        for risk in risks:
            st.markdown(f'<div class="{risk["css"]}">⚠️ <strong>{risk["Risk"]}</strong> | Prob: {risk["Probability"]} | Impact: {risk["Impact"]}<br>🛡️ Mitigation: {risk["Mitigation"]}</div>', unsafe_allow_html=True)

    with tabs[3]:
        st.subheader("📈 Progress Analysis")
        fig2 = go.Figure(go.Bar(x=tasks_df["Phase"], y=tasks_df["Progress"],
                               marker_color=["#00FFD4" if p==100 else "#ffd93d" if p>0 else "#4d9fff" for p in tasks_df["Progress"]],
                               text=tasks_df["Progress"], texttemplate="%{text}%", textposition="outside"))
        fig2.update_layout(paper_bgcolor="#0A1628", plot_bgcolor="#0d1f3a", font=dict(color="white"), height=350, yaxis_range=[0,120])
        st.plotly_chart(fig2, use_container_width=True)

    with tabs[4]:
        report = f"""# Project Status Report
## {project_name}

**Client:** {client}
**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M")}
**Report by:** JK Data Lab AI Agent

## Executive Summary
Project is {overall_progress}% complete with {completed}/{len(tasks_df)} phases done.
Budget utilization: ${spent:,} of ${budget:,} ({spent/budget*100:.0f}%)

## Phase Status
{chr(10).join([f"- {r['Phase']}: {r['Progress']}% ({r['Status']})" for _, r in tasks_df.iterrows()])}

## Key Risks
{chr(10).join([f"- {r['Risk']}: {r['Probability']} probability, {r['Impact']} impact" for r in risks])}

## Recommendations
1. Maintain current velocity to meet deadline
2. Address high-probability risks proactively
3. Weekly stakeholder updates recommended

*Generated by JK Data Lab Multi-Agent Project Manager*
*www.jkdatalab.com | kinjal@jkdatalab.com*"""
        st.markdown(report)
        st.download_button("📥 Download Report", report, f"project_report_{project_name[:20]}.md")

st.markdown("---")
st.markdown("Built with ❤️ by **[JK Data Lab](https://www.jkdatalab.com)** | Multi-Agent Project AI")
