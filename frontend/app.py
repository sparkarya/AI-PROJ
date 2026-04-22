import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from backend.services.agent import run_agent
from backend.services.guardrails import validate
import json

st.set_page_config(page_title="ClaimSense AI", layout="wide")

# 🎨 PREMIUM CSS
st.markdown("""
<style>
.main {
    background-color: #F5F7FA;
}
.title {
    font-size: 40px;
    font-weight: bold;
    text-align: center;
}
.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 30px;
}
.card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.05);
}
.chat-user {
    background: #DCF8C6;
    padding: 10px;
    border-radius: 10px;
    margin: 5px;
}
.chat-bot {
    background: #E8F0FE;
    padding: 10px;
    border-radius: 10px;
    margin: 5px;
}
</style>
""", unsafe_allow_html=True)

# 🔥 HEADER
st.markdown("<div class='title'>💡 ClaimSense AI</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Smart Insurance Claim Assistant</div>", unsafe_allow_html=True)

# 📂 Load claims
with open("data/claims.json") as f:
    claims = json.load(f)

claim_ids = [c["claim_id"] for c in claims]

# 🔴 LAYOUT
col1, col2 = st.columns([1,2])

# 📊 LEFT PANEL (CLAIM SELECTOR)
with col1:
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("📂 Select Claim")

    selected_claim = st.selectbox("Choose Claim ID", claim_ids)

    claim_data = next((c for c in claims if c["claim_id"] == selected_claim), None)

    if claim_data:
        st.metric("Status", claim_data["status"])
        st.metric("Amount", claim_data["amount"])
        st.metric("Type", claim_data.get("type", "N/A"))

    st.markdown("</div>", unsafe_allow_html=True)

# 💬 RIGHT PANEL (CHAT)
with col2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("💬 Ask about your claim")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    query = st.chat_input("Ask anything (e.g., Why is my claim pending?)")

    if query:
        full_query = f"{query} for {selected_claim}"

        valid, msg = validate(full_query)

        if not valid:
            st.error(msg)
        else:
            with st.spinner("Analyzing..."):
                response = run_agent(full_query)

            st.session_state.messages.append(("user", query))
            st.session_state.messages.append(("bot", response))

    # Display chat
    for role, msg in st.session_state.messages:
        if role == "user":
            st.markdown(f"<div class='chat-user'>{msg}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-bot'>{msg}</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# 🔥 SMART SUGGESTIONS
st.divider()
st.subheader("⚡ Quick Questions")

q1, q2, q3 = st.columns(3)

if q1.button("Check Status"):
    st.session_state.messages.append(("user", "Check status"))
    st.session_state.messages.append(("bot", run_agent(f"status of {selected_claim}")))

if q2.button("Why Pending?"):
    st.session_state.messages.append(("user", "Why pending"))
    st.session_state.messages.append(("bot", run_agent(f"why is {selected_claim} pending")))

if q3.button("Claim Amount"):
    st.session_state.messages.append(("user", "Claim amount"))
    st.session_state.messages.append(("bot", run_agent(f"amount of {selected_claim}")))