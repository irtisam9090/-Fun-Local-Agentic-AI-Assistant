"""Streamlit demo.  Run:  streamlit run streamlit_app.py"""
import streamlit as st

from app.agent import TrendPilotAgent, format_result
from app.main import PLATFORMS, TONES, OUTPUT_TYPES
from app import tools

st.set_page_config(page_title="TrendPilot", page_icon="🚀", layout="wide")
st.title("🚀 TrendPilot — Local Agentic AI for Viral Content")
st.caption(f"Powered by Ollama • model: {tools.MODEL}")

with st.sidebar:
    st.header("Memory")
    agent = TrendPilotAgent(verbose=False)
    st.write(agent.memory.summary())
    for e in reversed(agent.memory.history(5)):
        st.markdown(f"- **{e['topic']}** ({e['platform']})")

topic = st.text_input("Topic", "YOLOv8 helmet detection project")
c1, c2, c3 = st.columns(3)
platform = c1.selectbox("Platform", PLATFORMS)
tone = c2.selectbox("Tone", TONES)
output_type = c3.selectbox("Output type", OUTPUT_TYPES, index=1)

if st.button("Generate", type="primary"):
    with st.spinner("Agent is planning and calling tools..."):
        try:
            st.session_state["result"] = agent.run(topic, platform, tone, output_type)
        except RuntimeError as e:
            st.error(str(e))

r = st.session_state.get("result")
if r:
    st.success("Tools called: " + " → ".join(r["tools_used"]))
    with st.expander("Agent plan", expanded=False):
        st.text(r["plan"])
    st.subheader("Final output")
    st.text(format_result(r))
    st.download_button("Save result (.md)", format_result(r),
                       file_name=r["saved_file"].split("/")[-1], mime="text/markdown")
    st.info(f"Also saved automatically to: {r['saved_file']}")
