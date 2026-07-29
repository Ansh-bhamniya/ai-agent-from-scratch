from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()


llm = ChatOpenAI( model = "gpt-4o-mini")

response = llm.invoke("who is the CEO of apple?")
print(response)