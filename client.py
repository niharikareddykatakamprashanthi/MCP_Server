from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
import asyncio
import os

async def main():
    client = MultiServerMCPClient(
        {
            "Math":{
                "command":"uv",
                "args":["run", "mathserver.py"], #Ensure correct absolute path
                "transport":"stdio",
            },
             "Weather":{
                "url":"http://localhost:8000/mcp", #Ensure correct absolute path
                "transport":"streamable_http",
            }
        }
    )
    api_key = os.getenv("OPENAI_API_KEY")
    tools = await client.get_tools()
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, api_key=api_key)
    agent = create_react_agent(llm, tools)
    math_response = await agent.ainvoke(
        {"messages":[{"role":"user","content":"whats (3+5)*12"}]})
    print("Math response:",math_response['messages'][-1].content)

    weather_response = await agent.ainvoke(
        {"messages":[{"role":"user","content":"whats the weather in New York"}]})
    print("Weather response:",weather_response['messages'][-1].content)

asyncio.run(main())