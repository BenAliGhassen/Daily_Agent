import asyncio
from fastmcp import Client
from server import mcp

client = Client(mcp)



async def main():
    async with client:
        rsp = await client.call_tool('hello',{'name': "Gasston"})
        print(rsp)





asyncio.run(main())    