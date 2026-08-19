from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient


def search(query: str) -> str:
    """
    Tool will search on the internet for information. 
    It will return the information as a string
    Args:
        query: What to search on the internet
    Returns:
        The search result
    """
    print("Searching ...")
    tavily = TavilyClient()
    return tavily.search(query=query)


def main():
    llm = ChatOpenAI(model="gpt-4.1-nano")
    tools = [search]
    agent = create_agent(model=llm, tools=tools)
    

    result = agent.invoke(input={ "messages" : [HumanMessage(content="What does Mahant Swami Maharal's latest Vicharan schedule look like?")] })

if __name__ == "__main__":
    main()

