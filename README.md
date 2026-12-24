# AI Research Agent

A single CrewAI agent that searches the web and writes a research report.

- LLM: `openai/gpt-oss-120b` on Groq
- Search: DuckDuckGo through the `ddgs` package
- Web page: Streamlit

## Files

| File | What it does |
| --- | --- |
| `app.py` | The web page |
| `research_agent.py` | The AI agent, its task and the LLM |
| `search_tool.py` | The web search tool |
| `requirements.txt` | The libraries to install |

## Deploy

1. Create a free API key at https://console.groq.com/keys
2. Upload these files to a GitHub repository.
3. Go to https://share.streamlit.io and create an app from the repository.
4. Set the main file to `app.py`.
5. In Advanced settings choose Python 3.12 and add this secret:

       GROQ_API_KEY = "gsk_your_key_here"

6. Click Deploy.

Never put your real API key in a file on GitHub.
