"""Exercise actual MCP stdio transport in an isolated test process."""
import asyncio
import sys
import unittest
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
ROOT=Path(__file__).resolve().parents[2]
class MCPTests(unittest.IsolatedAsyncioTestCase):
    async def test_protocol(self):
        params=StdioServerParameters(command=sys.executable,args=[str(ROOT/"tools/ox_saas_mcp.py")])
        async with stdio_client(params) as (read,write):
            async with ClientSession(read,write) as session:
                await session.initialize()
                tools=await session.list_tools()
                self.assertEqual({t.name for t in tools.tools},{"list_engines","get_engine","preview_project"})
                result=await session.call_tool("get_engine",{"engine_id":"ox-saas-gateway"})
                self.assertFalse(result.isError)
                self.assertIn("ox-saas-gateway",str(result.content))
                result=await session.call_tool("list_engines",{})
                self.assertFalse(result.isError)
                self.assertIn("ox-saas-n8n",str(result.content))
                result=await session.call_tool("preview_project",{"operation":"python-react","name":"demo","kind":"crm"})
                self.assertFalse(result.isError)
                self.assertIn("awaiting-local-approval",str(result.content))
                result=await session.call_tool("preview_project",{"operation":"shell","name":"demo","kind":"crm"})
                self.assertTrue(result.isError)
if __name__=="__main__": unittest.main()
