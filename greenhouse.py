# greenhouse.py
import streamlit as st
import pandas as pd
import os
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools.tavily_search import TavilySearchResults

# ---------------- API KEYS ----------------
# Gemini API Key
GOOGLE_API_KEY = "AIzaSyDq1U2rWErWNehU9jCTp4I3EWS6iwF6JCQ"

# Tavily API Key
TAVILY_API_KEY = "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"
os.environ["TAVILY_API_KEY"] = TAVILY_API_KEY   # Env variable set kar rahe hain

# ---------------- GOOGLE GEMINI LLM ----------------
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    temperature=0,
    google_api_key=GOOGLE_API_KEY
)

# ---------------- SEARCH TOOL (Tavily) ----------------
search = TavilySearchResults(max_results=3)

# ---------------- AGENT TASK FUNCTIONS ----------------
def news_analyst():
    query = "recent city-level sustainability projects in the past year"
    result = search.run(query)
    return f"📰 **News Analyst Report:**\n{result}"

def data_analyst():
    try:
        if not os.path.exists("air_quality.csv"):
            demo_data = """date,pm25,pm10,no2,o3
2025-07-01,55,92,28,20
2025-07-02,48,85,26,22
2025-07-03,60,100,30,19
2025-07-04,45,80,25,21
2025-07-05,52,88,27,20"""
            with open("air_quality.csv", "w") as f:
                f.write(demo_data)

        df = pd.read_csv("air_quality.csv")
        df["date"] = pd.to_datetime(df["date"])

        summary = df.describe().to_string()

        st.subheader("📊 Air Quality Data Trends")
        st.line_chart(df.set_index("date")[["pm25", "pm10", "no2", "o3"]])
        st.bar_chart(df.set_index("date")[["pm25", "pm10"]])

        return f"📊 **Data Analyst Report:**\nHere is the summary of air quality trends:\n{summary}"

    except Exception as e:
        return f"⚠️ Error reading data: {e}"

def policy_reviewer():
    query = "latest government city sustainability policies site:.gov"
    result = search.run(query)
    return f"📑 **Policy Reviewer Report:**\n{result}"

def innovation_scout():
    query = "urban sustainability technology innovations"
    result = search.run(query)
    return f"💡 **Innovation Scout Report:**\n{result}"

# ---------------- STREAMLIT UI ----------------
st.set_page_config(page_title="Multi-Agent Task Force: Mission Sustainability", layout="wide")
st.title("🌍 Multi-Agent Task Force: Mission Sustainability")

mode = st.radio("Choose Mode:", ["Single Agent", "Full Task Force"])

if mode == "Single Agent":
    choice = st.selectbox("Pick an Agent:", 
                          ["News Analyst", "Data Analyst", "Policy Reviewer", "Innovation Scout"])
    if st.button("Run Agent"):
        if choice == "News Analyst":
            st.markdown("## 📰 News Analyst Findings")
            st.write(news_analyst())
        elif choice == "Data Analyst":
            st.markdown("## 📊 Data Analyst Findings")
            result = data_analyst()
            st.write(result)
        elif choice == "Policy Reviewer":
            st.markdown("## 📑 Policy Reviewer Findings")
            st.write(policy_reviewer())
        elif choice == "Innovation Scout":
            st.markdown("## 💡 Innovation Scout Findings")
            st.write(innovation_scout())

elif mode == "Full Task Force":
    if st.button("Run All Agents"):
        st.header("📝 Combined Sustainability Proposal")

        st.markdown("### 📰 News Analyst")
        st.write(news_analyst())

        st.markdown("### 📊 Data Analyst")
        data = data_analyst()
        st.write(data)

        st.markdown("### 📑 Policy Reviewer")
        st.write(policy_reviewer())

        st.markdown("### 💡 Innovation Scout")
        st.write(innovation_scout())

        st.success("✅ Proposal generated successfully! All agents have contributed.")
