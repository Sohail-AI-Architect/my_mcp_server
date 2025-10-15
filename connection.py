# connection.py
from my_mcp_client.mcp_client_class import MCPClient
import asyncio

async def main():
    async with MCPClient("http://127.0.0.1:8000/mcp/") as client:
        # Call the "plus" tool
        res = await client.call_tool("plus", {"n1": 1000, "n2": 200})
        
        # Print the final LLM message (first content element)
        print(res.content[0].text)

if __name__ == "__main__":
    asyncio.run(main())
