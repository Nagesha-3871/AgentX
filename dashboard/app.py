import streamlit as st
import sqlite3
import pandas as pd
import json
import os
import sys
from datetime import datetime

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agentx.core import DB_NAME

st.set_page_config(page_title="AgentX Executive Dashboard", layout="wide")
st.title("📈 AgentX Performance Monitor")

def load_traces():
    if not os.path.exists(DB_NAME):
        return pd.DataFrame()
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM traces ORDER BY timestamp DESC", conn)
    conn.close()
    return df

def generate_plain_english_report(df):
    report = "AGENTX EXECUTIVE SUMMARY REPORT\n"
    report += "=" * 40 + "\n\n"
    
    total = len(df)
    failed = len(df[df['status'] == 'error'])
    success_rate = ((total - failed) / total * 100) if total > 0 else 0
    
    report += f"Total Agents Monitored: {total}\n"
    report += f"Success Rate: {success_rate:.1f}%\n\n"
    
    report += "DETAILED FAILURE ANALYSIS:\n"
    report += "-" * 30 + "\n"
    
    failures = df[df['status'] == 'error']
    if failures.empty:
        report += "✅ Great news! No failures detected in this session.\n"
    else:
        for _, row in failures.iterrows():
            report += f"\n🔴 Agent: {row['step_name']}\n"
            
            # Plain English Reasoning
            error_msg = str(row['error_message']).lower()
            if "timeout" in error_msg:
                reason = "The agent took too long to respond (Network Lag)."
                solution = "Check your internet connection or increase the timeout limit."
            elif "token" in error_msg or "limit" in error_msg:
                reason = "The agent tried to process too much information at once."
                solution = "Break the task into smaller chunks or summarize the input first."
            elif "key" in error_msg or "permission" in error_msg:
                reason = "The agent was blocked because of missing credentials."
                solution = "Verify that your API keys are correct and active."
            else:
                reason = f"The agent encountered an unexpected issue: {row['error_message']}"
                solution = "Review the code logic for this specific step."
                
            report += f"   Cause: {reason}\n"
            report += f"   Solution: {solution}\n"
            
    filename = f"agentx_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w") as f:
        f.write(report)
    return filename

df = load_traces()

if df.empty:
    st.info("No data available. Run your agents to start monitoring.")
else:
    # --- Stock Market Style Metrics ---
    st.subheader("Live Market Status")
    c1, c2, c3, c4 = st.columns(4)
    
    total = len(df)
    failed = len(df[df['status'] == 'error'])
    success = total - failed
    avg_time = df['duration'].mean()
    
    c1.metric("Total Agents", total)
    c2.metric("Successful Runs", success, delta=None, delta_color="normal")
    
    # Delta logic for failures (Red if high, Green if low)
    fail_delta = -failed if failed > 0 else 0
    c3.metric("Failed Runs", failed, delta=fail_delta, delta_color="inverse")
    
    c4.metric("Avg Response Time", f"{avg_time:.2f}s")

    # --- Visual Timeline ---
    st.subheader("Performance Trend")
    st.line_chart(df.set_index('timestamp')['duration'])

    # --- Detailed Table with Plain English ---
    st.subheader("Agent Activity Log")
    
    for index, row in df.iterrows():
        icon = "🟢" if row['status'] == 'success' else "🔴"
        with st.expander(f"{icon} {row['step_name']} ({row['duration']:.2f}s)"):
            if row['status'] == 'error':
                st.error(f"**Why it failed:** {row['error_message']}")
                
                # Simple Logic for Non-Tech Explanation
                err_lower = str(row['error_message']).lower()
                if "timeout" in err_lower:
                    st.info("💡 **Simple Fix:** The system was too slow. Try again or check the network.")
                elif "token" in err_lower:
                    st.info("💡 **Simple Fix:** The input was too large. Try splitting the data.")
                else:
                    st.info("💡 **Simple Fix:** Check the input data for errors.")
            else:
                st.success("Status: Completed Successfully")

    # --- Download Report Button ---
    st.markdown("---")
    col1, col2 = st.columns([1, 4])
    with col1:
        if st.button("📄 Download Executive Report"):
            report_file = generate_plain_english_report(df)
            with open(report_file, 'r') as f:
                st.download_button(
                    label="Download .txt",
                    data=f,
                    file_name=report_file,
                    mime='text/plain'
                )