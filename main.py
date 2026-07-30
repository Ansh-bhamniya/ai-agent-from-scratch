from dotenv import load_dotenv
load_dotenv()

from pydantic import BaseModel

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tool_calling_agent, AgentExecutor

from tools import search_tool, save_tool


class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]


llm = ChatOpenAI(
    model="gpt-4o-mini"
)

parser = PydanticOutputParser(
    pydantic_object=ResearchResponse
)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a research assistant.

Use the Tavily search tool whenever current or external information is needed.

If the user asks to save, export, or write the research to a file, you MUST use the save_text_to_file tool.

Always return ONLY the following JSON format.

{format_instructions}
""",
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(
    format_instructions=parser.get_format_instructions()
)

tools = [
    search_tool,
    save_tool,
]

agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=tools,
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
)

query = input("What can I help you today?\n")

raw_response = agent_executor.invoke(
    {
        "query": query
    }
)

try:
    structured_response = parser.parse(raw_response["output"])
    print(structured_response)

except Exception as e:
    print("Error parsing response:", e)
    print(raw_response)