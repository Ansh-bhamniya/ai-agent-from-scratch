from dotenv import load_dotenv
from datetime import datetime
from langchain.tools import Tool
from langchain_community.tools.tavily_search import TavilySearchResults

load_dotenv()


def save_text_to_file(data: str) -> str:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("research_output.txt", "a", encoding="utf-8") as f:
        f.write(f"--- Research Output ---\n")
        f.write(f"Timestamp: {timestamp}\n\n")
        f.write(data)
        f.write("\n\n")

    return "Research saved successfully."


save_tool = Tool(
    name="save_text_to_file",
    func=save_text_to_file,
    description="Save the research to a text file.",
)

search_tool = TavilySearchResults(max_results=5)