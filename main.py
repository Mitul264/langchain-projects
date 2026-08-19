from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from typing import List
from pydantic import BaseModel, Field

class VicharanPlace(BaseModel):
    """ The dates and place of the vicharan """
    place: str = Field(description="The name of the place being visited")
    start_date: str = Field(description="The date of the vicharan/visit at that place")
    end_date: str = Field(description="The end date of the vicharan/visit at that place")

class AgentResponse(BaseModel):
    """ The response object that should be returned by the agent"""
    visitations: List[VicharanPlace] = Field(default_factory=list, description="All places that will be visited")

def main():
    llm = ChatOpenAI(model="gpt-4.1-nano")
    tools = [TavilySearch()]
    agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)
    
    result = agent.invoke(input={ "messages" : [HumanMessage(content="What does Mahant Swami Maharal's latest Vicharan schedule look like?")] })

if __name__ == "__main__":
    main()

