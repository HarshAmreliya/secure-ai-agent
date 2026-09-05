import asyncio
import os

from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient

from dotenv import load_dotenv

load_dotenv()

MCP_SERVER_URL = os.getenv("MCP_SERVER_URL")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

SYSTEM_PROMPT = (
    "You are a helpful customer support agent. Use the available tools to look up customer info, find order id, get product info, and process refunds. Always confirm details with the tools before answering."
)

mcp_server_config = {
    "support": {
        "url": MCP_SERVER_URL,
        "transport": "streamable_http"
    }
}

async def main() -> None:
    client = MultiServerMCPClient(mcp_server_config)
    mcp_tools = await client.get_tools()
    agent = create_agent(ChatGroq(model="openai/gpt-oss-20b",api_key=GROQ_API_KEY), mcp_tools, system_prompt=SYSTEM_PROMPT)
    query = "Please look up the order ID for customer 'CUST001', get the product info of all orders made by the specified customer."
    result = await agent.ainvoke({"messages":[("user",query)]})
    print(result["messages"][-1].content)

if __name__=="__main__":
    asyncio.run(main())