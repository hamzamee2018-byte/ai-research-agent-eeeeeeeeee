"""The free web search tool the agent uses (no API key needed)."""

from crewai.tools import tool
from ddgs import DDGS

MAX_RESULTS = 4      # results per search
MAX_SNIPPET = 300    # characters per result (keeps us under Groq's free limits)
MAX_SEARCHES = 3     # searches per report


def search_web(query: str) -> list:
    """Search DuckDuckGo first. If it fails, let ddgs try other free engines."""
    for backend in ("duckduckgo", "auto"):
        try:
            results = DDGS().text(query, backend=backend, max_results=MAX_RESULTS)
            if results:
                return results
        except Exception as error:
            print(f"Search with backend '{backend}' failed: {error}")
    return []


def make_search_tool(found_links: list):
    """Create a new search tool for each report.

    Every link the search returns is also saved in found_links.
    """

    @tool("web_search", max_usage_count=MAX_SEARCHES)
    def web_search(query: str) -> str:
        """Search the web for information. Input is a short search query."""
        results = search_web(query)
        if not results:
            return "No results found. Try a shorter, different query."

        lines = []
        for item in results:
            link = item.get("href", "")
            found_links.append(link)
            lines.append(
                f"Title: {item.get('title', '')}\n"
                f"Link: {link}\n"
                f"Summary: {item.get('body', '')[:MAX_SNIPPET]}"
            )
        return "\n\n".join(lines)

    return web_search
