"""
Which AI Tool Should I Use?
---------------------------
A decision app that recommends a free AI tool based on what you're
trying to do, drawn from a comparison of 6 research/visualization tools.

Run locally:   streamlit run app.py
Deploy free:   push this folder to GitHub, then deploy on
               https://streamlit.io/cloud (Streamlit Community Cloud).
"""

import streamlit as st
from tools_data import TOOLS, GOAL_OPTIONS

st.set_page_config(page_title="Which AI Tool Should I Use?", page_icon="🧭", layout="centered")

st.title("🧭 Which AI Tool Should I Use?")
st.write(
    "There's no single 'best' AI tool — the right one depends on what you're trying to do. "
    "Pick your goal below and get a recommendation with the reasoning behind it."
)

tab_decide, tab_browse = st.tabs(["🎯 Get a recommendation", "📋 Browse all tools"])

# ---------- TAB 1: Decision ----------
with tab_decide:
    st.subheader("What are you trying to do right now?")

    choice_key = st.radio(
        "Choose the closest match:",
        options=[key for key, _ in GOAL_OPTIONS],
        format_func=lambda key: TOOLS[key]["goal"],
        label_visibility="collapsed",
    )

    if choice_key:
        tool = TOOLS[choice_key]
        st.divider()
        st.markdown(f"### ✅ Use: {tool['name']}")
        st.write(f"**Best for:** {tool['best_for']}")
        st.write(f"**Why this tool specifically:** {tool['differentiator']}")
        st.write(f"**Why not the others:** {tool['why_not_others']}")
        st.link_button(f"Open {tool['name']}", tool["url"])

# ---------- TAB 2: Browse all ----------
with tab_browse:
    st.write("All 6 tools, side by side, in case your situation doesn't fit neatly into one category.")
    for key, tool in TOOLS.items():
        with st.expander(tool["name"]):
            st.write(f"**Best for:** {tool['best_for']}")
            st.write(f"**Key differentiator:** {tool['differentiator']}")
            st.link_button(f"Open {tool['name']}", tool["url"])

st.divider()
st.caption("Built as a portfolio project mapping free AI tools to the tasks they're actually best at.")
