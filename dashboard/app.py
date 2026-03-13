import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from data_loader import load_metrics, load_evaluations, get_latest_queries, load_graph_stats
from observability.live_stream.event_bus import get_events
import json
import time
import requests
# import threading # Removed to fix ScriptRunContext warning

# Page Config
st.set_page_config(page_title="Vintro AI | Control Center", layout="wide", initial_sidebar_state="expanded")

# Custom CSS for Professional Light Theme
st.markdown("""
<style>
.main { background-color: #f5f7fb; }
.block-container { padding-top: 2rem; }
h1, h2, h3 { color: #1f2937; }
[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #e5e7eb;
}
[data-testid="stMetricValue"] { color: #111827; font-weight: bold; }
[data-testid="stMetricLabel"] { color: #6b7280; }
.status-pill {
    padding: 8px 15px;
    border-radius: 20px;
    font-size: 0.9rem;
    font-weight: 600;
    margin-bottom: 5px;
}
.status-active { background-color: #dcfce7; color: #166534; border: 1px solid #bbf7d0; box-shadow: 0 0 10px rgba(22, 101, 52, 0.2); }
.status-inactive { background-color: #f3f4f6; color: #9ca3af; border: 1px solid #e5e7eb; }
.response-box {
    background-color: white;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.05);
    min-height: 100px;
    color: #374151;
}
</style>
""", unsafe_allow_html=True)

# Session State
if "last_response" not in st.session_state:
    st.session_state.last_response = ""
if "is_processing" not in st.session_state:
    st.session_state.is_processing = False
if "pipeline_stage" not in st.session_state:
    st.session_state.pipeline_stage = "Idle"

def update_live_data():
    """Fetches events from the live event bus."""
    new_events = get_events()
    if new_events:
        for event in new_events:
            if "stage" in event:
                st.session_state.pipeline_stage = event["stage"]
        return True
    return False

# Sidebar
st.sidebar.header("🚀 Vintro OS")
section = st.sidebar.radio("Navigation", ["Control Center", "System Analytics", "Knowledge Graph"])

if section == "Control Center":
    st.title("🚀 Vintro AI Control Center")
    st.divider()

    # Query Input Section
    st.markdown("### Ask Vintro AI")
    query_input = st.text_input("Enter your question", placeholder="Ask anything...", key="query_input")
    
    if st.button("Ask Vintro", disabled=st.session_state.is_processing):
        if query_input:
            st.session_state.is_processing = True
            st.session_state.last_response = ""
            st.session_state.pipeline_stage = "query_received"
            
            # Synchronous call to keep Streamlit UI operations in the main thread
            try:
                res = requests.post("http://localhost:8000/query", json={"query": query_input}, timeout=60)
                if res.status_code == 200:
                    st.session_state.last_response = res.json().get("response", "No response content.")
                else:
                    st.session_state.last_response = f"API Error: {res.status_code}"
            except Exception as e:
                st.session_state.last_response = f"Connection Error: {str(e)}"
            finally:
                st.session_state.is_processing = False
                st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    
    col_act, col_res = st.columns([1, 2])

    with col_act:
        st.markdown("### 🧠 Pipeline Monitor")
        act_placeholder = st.empty()
        st.markdown("---")
        st.markdown("### 🧠 Multi-Agent Activity")
        agents_placeholder = st.empty()
        st.markdown("---")
        st.markdown("### 🧠 Task Planning")
        plan_placeholder = st.empty()
        st.markdown("---")
        st.markdown("### 🧠 Self-Improvement Insights")
        improvement_placeholder = st.empty()

    with col_res:
        st.markdown("### 💬 Response")
        res_placeholder = st.empty()

    # Refresh Loop
    while st.session_state.is_processing:
        update_live_data()
        
        with act_placeholder.container():
            st.markdown("## 🧠 AI Thinking Pipeline")
            
            # User requested stages
            stages = [
                ("query_received", "Query Received"),
                ("goal_reasoning", "Goal Reasoning"),
                ("planning", "Autonomous Planning"),
                ("multi_agent", "Multi-Agent Collaboration"),
                ("rag_retrieval", "RAG Retrieval"),
                ("internet_search", "Internet Research"),
                ("tree_of_thought", "Tree-of-Thought"),
                ("model_ensemble", "Model Ensemble"),
                ("hallucination_check", "Hallucination Check"),
                ("self_improvement", "Self-Improvement"),
                ("answer_generated", "Answer Generated")
            ]
            
            # Persistent state for events
            if "pipeline_events" not in st.session_state:
                st.session_state.pipeline_events = {}
            
            # Fetch new events and update state
            events = get_events()
            for event in events:
                if "stage" in event and "status" in event:
                    st.session_state.pipeline_events[event["stage"]] = event["status"]
                    # Update global stage for progress calc
                    if event["status"] == "running" or event["status"] == "completed":
                        st.session_state.pipeline_stage = event["stage"]
                    
                    # Capture specific agent data
                    if "agent" in event:
                        st.session_state.pipeline_events[event["agent"]] = event["status"]
                        st.session_state.pipeline_events["planning_data"] = {
                            "goal": query_input,
                            "tasks": event.get("tasks", []),
                            "status": event["status"]
                        }
                    
                    if event["stage"] == "self_improvement":
                        st.session_state.pipeline_events["self_improvement_data"] = {
                            "issues": event.get("issues", []),
                            "actions": event.get("actions", [])
                        }

            # Calculate progress
            stage_ids = [s[0] for s in stages]
            if st.session_state.pipeline_stage in stage_ids:
                progress_idx = stage_ids.index(st.session_state.pipeline_stage)
                # Completion logic
                if st.session_state.pipeline_stage == "answer_generated" and st.session_state.pipeline_events.get("answer_generated") == "completed":
                    progress_value = 1.0
                else:
                    progress_value = (progress_idx + 0.5) / len(stages)
            else:
                progress_value = 0.0
            
            st.progress(min(progress_value, 1.0))
            
            # Render each stage
            for stage_id, label in stages:
                status = st.session_state.pipeline_events.get(stage_id, "inactive")
                if status == "running":
                    st.warning(f"🔄 {label}")
                elif status == "completed":
                    st.success(f"✅ {label}")
                else:
                    st.markdown(f'<div class="status-pill status-inactive">{label}</div>', unsafe_allow_html=True)
            
            # Task Planning visualization
            with plan_placeholder.container():
                planning_data = st.session_state.pipeline_events.get("planning_data", {"goal": query_input, "tasks": [], "status": "inactive"})
                if "planning" in st.session_state.pipeline_events:
                    # Update with latest planning event data if available
                    # Note: We'll capture this from the event stream if added there
                    pass 
                
                if planning_data.get("tasks"):
                    st.write(f"**Goal:** {planning_data['goal']}")
                    for i, task in enumerate(planning_data["tasks"]):
                        st.info(f"Task {i+1}: {task}")
                else:
                    st.write("No active plan.")
            
            # Multi-Agent Activity visualization
            with agents_placeholder.container():
                agent_states = {
                    "research": st.session_state.pipeline_events.get("research", "inactive"),
                    "reasoning": st.session_state.pipeline_events.get("reasoning", "inactive"),
                    "coding": st.session_state.pipeline_events.get("coding", "inactive"),
                    "verification": st.session_state.pipeline_events.get("verification", "inactive")
                }
                
                cols = st.columns(4)
                agent_labels = ["Research", "Reasoning", "Coding", "Verification"]
                for i, (key, label) in enumerate(zip(agent_states.keys(), agent_labels)):
                    with cols[i]:
                        color = "green" if agent_states[key] == "completed" else "gray"
                        st.markdown(f"**{label}**")
                        st.markdown(f'<div style="width:10px; height:10px; border-radius:50%; background-color:{color}; display:inline-block; margin-right:5px;"></div>{agent_states[key]}', unsafe_allow_html=True)
            
            # Self-Improvement Insights visualization
            with improvement_placeholder.container():
                improvement_data = st.session_state.pipeline_events.get("self_improvement_data", {"issues": [], "actions": []})
                if improvement_data["issues"]:
                    st.warning(f"**Issues Detected:** {', '.join(improvement_data['issues'])}")
                    for action in improvement_data["actions"]:
                        st.success(f"**Action:** {action}")
                else:
                    st.write("No operational issues detected.")
        
        with res_placeholder.container():
            st.info("Vintro is processing your query...")
        
        time.sleep(0.5)

    # Final State: Cleanup session events for next run
    if not st.session_state.is_processing:
        if "pipeline_events" in st.session_state:
            del st.session_state.pipeline_events
        with act_placeholder.container():
            stages = [
                ("query_received", "Query Received"),
                ("goal_reasoning", "Goal Reasoning"),
                ("planning", "Autonomous Planning"),
                ("multi_agent", "Multi-Agent Collaboration"),
                ("rag_retrieval", "RAG Retrieval"),
                ("internet_search", "Internet Research"),
                ("tree_of_thought", "Tree-of-Thought"),
                ("model_ensemble", "Model Ensemble"),
                ("hallucination_check", "Hallucination Check"),
                ("self_improvement", "Self-Improvement"),
                ("answer_generated", "Answer Generated")
            ]
            for stage_id, label in stages:
                # If we have a response, show all as done or just the last active
                color = "status-active" if st.session_state.last_response else "status-inactive"
                st.markdown(f'<div class="status-pill {color}">{label}</div>', unsafe_allow_html=True)

        with res_placeholder.container():
            if st.session_state.last_response:
                st.markdown(f'### 💬 AI Response')
                st.markdown(f'<div class="response-box">{st.session_state.last_response}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="response-box" style="color: #9ca3af;">Awaiting question...</div>', unsafe_allow_html=True)

elif section == "System Analytics":
    st.title("⚡ System Performance")
    st.divider()
    df_queries = get_latest_queries()
    if not df_queries.empty:
        col1, col2, col3 = st.columns(3)
        accuracy_val = df_queries['accuracy'].mean()
        latency_val = df_queries['latency'].mean()
        token_count = len(df_queries) * 500 # Simulated token count for display
        
        with col1: st.metric("Accuracy", f"{accuracy_val:.2f}")
        with col2: st.metric("Latency", f"{latency_val:.2f}s")
        with col3: st.metric("Tokens", f"{token_count:,}")
        
        st.markdown("### 📊 Performance Metrics")
        st.plotly_chart(px.line(df_queries, x="timestamp", y="accuracy", title="Accuracy Over Time"), width="stretch")
        st.plotly_chart(px.area(df_queries, x="timestamp", y="latency", title="Latency Trend"), width="stretch")
    else:
        st.info("No analytics data available.")

elif section == "Knowledge Graph":
    st.title("💾 Knowledge Base")
    st.divider()
    graph_stats = load_graph_stats()
    st.metric("Graph Nodes", graph_stats["nodes"])
    st.metric("Graph Relations", graph_stats["edges"])

st.sidebar.markdown("---")
st.sidebar.info("Vintro AI v1.3.0")
