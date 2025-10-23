import streamlit as st
import json
import spacy
from datetime import datetime

nlp = spacy.load("en_core_web_sm")

with open("troubleshooting_knowledge_base.json", "r") as f:
    knowledge_base = json.load(f)

st.set_page_config(page_title="Smart Troubleshooter", page_icon="🧠", layout="centered")
st.title("🧠 Smart Troubleshooter Assistant")
st.write("Describe your technical issue and get AI-powered suggestions instantly.")

user_input = st.text_input("💬 Describe your problem:", "")

def find_best_match(user_input, knowledge_base):
    best_match, best_score = None, 0
    for issue, details in knowledge_base.items():
        doc1 = nlp(user_input.lower())
        doc2 = nlp(details["symptom"].lower())
        sim = doc1.similarity(doc2)
        if sim > best_score:
            best_score = sim
            best_match = details["solution"]
    if best_score > 0.7:
        return best_match
    return "❌ No matching issue found in the knowledge base."

if st.button("🔍 Find Solution"):
    if user_input.strip():
        st.success(f"💡 Solution: {find_best_match(user_input, knowledge_base)}")
    else:
        st.warning("⚠️ Please enter your problem first.")

if "internet" in user_input.lower() or "slow connection" in user_input.lower():
    st.divider()
    st.subheader("📡 Internet Troubleshooting")
    response = st.radio("Have you tried restarting your router?", ["Yes", "No"], index=1)
    if response == "No":
        st.info("Please restart your router and check again.")
    else:
        st.info("Try resetting network settings or contact your provider.")

st.divider()
st.caption("Built with ❤️ using Streamlit + spaCy | Hosted on Azure ML Studio")
