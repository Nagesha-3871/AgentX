import streamlit as st
import sqlite3
import pandas as pd
import json
import os
import sys

# Ensure we can find the agentx package and the test script
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agentx.core import DB_NAME

st.set_page_config(page_title="AgentX Dashboard", layout="wide")
st.title("🕵️ AgentX Trace Dashboard")

def load_traces():
    if not os.path.exists(DB_NAME):
        return pd.DataFrame()
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM traces ORDER BY timestamp DESC", conn)
    conn.close()
    return df

def display_data(data_str, label):
    st.markdown(f"**{label}:**")
    if not data_str or data_str == "None":
        st.text("No data")
        return
    
    try:
        parsed = json.loads(data_str)
        if isinstance(parsed, str):
            st.code(parsed, language="text")
        else:
            st.json(parsed)
    except json.JSONDecodeError:
        st.code(data_str, language="python")

df = load_traces()

if df.empty:
    st.info("No traces found. Run your agent script first!")
else:
    # Summary Metrics with Colors
    col1, col2, col3 = st.columns(3)
    total = len(df)
    failed = len(df[df['status'] == 'error'])
    success = total - failed
    
    col1.metric("Total Steps", total)
    col2.metric("✅ Successful", success)
    col3.metric("❌ Failed", failed)

    st.subheader("Performance Overview")
    st.bar_chart(df.set_index('step_name')['duration'])
    
    st.subheader("Trace Details")
    
    for index, row in df.iterrows():
        # Determine color and icon based on status
        status_icon = "🟢" if row['status'] == 'success' else "🔴"
        status_color = "green" if row['status'] == 'success' else "red"

        title_html = f'<span style="color:{status_color}">{status_icon}</span> **{row["step_name"]}** | {row["duration"]:.2f}s'
        
        with st.expander(title_html, expanded=False):
            col1, col2 = st.columns(2)
            
            with col1:
                display_data(row['input_data'], "Input")
            
            with col2:
                display_data(row['output_data'], "Output")
            
            if row['status'] == 'error':
                st.error(f"**⚠️ Error Message:**\n`{row['error_message']}`")
                
            # --- REPLAY LOGIC INTEGRATED HERE ---
            if st.button("🔄 Replay Step", key=f"rep_{index}"):
                try:
                    input_data = json.loads(row['input_data'])
                    args = input_data.get('args', [])
                    kwargs = input_data.get('kwargs', {})
                    
                    # Dynamically import the test module to find the function
                    import test_agent
                    func_to_run = getattr(test_agent, row['step_name'], None)
                    
                    if func_to_run:
                        with st.spinner(f"Re-running {row['step_name']}..."):
                            result = func_to_run(*args, **kwargs)
                        st.success("✅ Replay Successful!")
                        st.json(result)
                    else:
                        st.warning(f"Function '{row['step_name']}' not found in test_agent.py")
                        
                except Exception as e:
                    st.error(f"Replay failed: {str(e)}")