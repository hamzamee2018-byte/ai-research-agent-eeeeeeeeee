"""The web page. Streamlit runs this file."""

import streamlit as st

from research_agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("🔎 AI Research Agent")
st.write("Type a topic. The agent searches the web and writes a report.")


def get_api_key() -> str:
    """Read the Groq key from Streamlit Secrets."""
    try:
        return st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        return ""


api_key = get_api_key()
if not api_key:
    st.error("GROQ_API_KEY is missing. Add it in your app's Settings > Secrets.")
    st.stop()

with st.form("research_form"):
    topic = st.text_input(
        "Research topic",
        placeholder="Example: Solar energy in Pakistan",
        max_chars=200,
    )
    submitted = st.form_submit_button("Generate report")

if submitted:
    if not topic.strip():
        st.warning("Please type a topic first.")
    else:
        try:
            with st.spinner("Researching... this can take 1 to 3 minutes."):
                report, links = run_research(topic.strip(), api_key)
            # session_state keeps the report on screen after a button click
            st.session_state["report"] = report
            st.session_state["links"] = links
        except Exception as error:
            st.session_state.pop("report", None)
            message = str(error)
            if "429" in message or "413" in message or "rate_limit" in message:
                st.error("Groq free limit reached. Wait a minute and try again.")
            elif "401" in message:
                st.error("Groq rejected the API key. Check it in Secrets.")
            else:
                st.error("Something went wrong. Please try again.")
            with st.expander("Error details"):
                st.code(message)

if "report" in st.session_state:
    if not st.session_state["links"]:
        st.warning(
            "The web search returned nothing, so do not trust this report. "
            "Try again in a few minutes."
        )
    st.markdown(st.session_state["report"])
    st.download_button(
        "Download report",
        data=st.session_state["report"],
        file_name="research_report.md",
        mime="text/markdown",
    )
    if st.session_state["links"]:
        with st.expander("All links the search returned"):
            for link in st.session_state["links"]:
                st.write(link)
