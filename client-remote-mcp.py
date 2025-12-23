from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio
import traceback

server_params = StdioServerParameters(
    command="npx", 
    args=[
        "-y",
        "@openbnb/mcp-server-airbnb",
        "--ignore-robots-txt"
      ]
)

async def run():
    print("Starting Weather Client...")
    async with stdio_client(server_params) as (read, write):
        try:
            async with ClientSession(read, write) as session:
                print("Initializing session...")
                await session.initialize()
                
                print("Listing tools...")
                tools = await session.list_tools()
                print("Available tools:", tools)
                
                print("Invoking airbnb_search tool...")
                result = await session.call_tool("airbnb_search", arguments={"location": "San Francisco"})
                print("Airbnb Search Result:", result)
        except Exception as e:
            print("An error occurred:", e)
            traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(run())