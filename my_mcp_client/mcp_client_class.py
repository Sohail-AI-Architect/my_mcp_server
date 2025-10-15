from mcp import ClientSession
from typing import Optional
from contextlib import AsyncExitStack
from mcp.client.streamable_http import streamablehttp_client
from mcp.shared.context import RequestContext
from mcp.types import (
    CreateMessageRequestParams,
    CreateMessageResult,
    LoggingMessageNotificationParams,
    TextContent,
)


class MCPClient:
    def __init__(self, url: str):
        self.session: Optional[ClientSession] = None
        self.exit_stack = AsyncExitStack()
        self.url = url

    # -------------------- MOCK CALLBACK -------------------- #
    async def mock_llm(
        self,
        context: RequestContext[ClientSession, None],
        params: CreateMessageRequestParams,
    ) -> CreateMessageResult:
        """Simulate LLM reply."""
        return CreateMessageResult(
            role="assistant",
            content=TextContent(type="text", text="Hello world from llm"),
            model="gemini",
        )

    # -------------------- LOG CALLBACK -------------------- #
    async def log_notification(self, params: LoggingMessageNotificationParams):
        """Simulate server log notifications."""
        print("params ---->")
        print(f"  {params.data}")

    # -------------------- SESSION MANAGEMENT -------------------- #
    async def __aenter__(self):
        print("Enter session")
        read, write, _ = await self.exit_stack.enter_async_context(streamablehttp_client(self.url))
        self.session = await self.exit_stack.enter_async_context(
            ClientSession(
                read,
                write,
                sampling_callback=self.mock_llm,
                logging_callback=self.log_notification,
            )
        )
        await self.session.initialize()
        return self

    async def __aexit__(self, *args):
        print("Exit session")
        await self.exit_stack.aclose()

    # -------------------- TOOL LIST -------------------- #
    async def my_tools(self):
        response = await self.session.list_tools()
        return response.tools

    # -------------------- TOOL CALL -------------------- #
    async def call_tool(self, tool_name: str, parameters: dict):
        """Call a tool and return LLM message."""
        n1 = parameters.get("n1", 0)
        n2 = parameters.get("n2", 0)

        # ✅ Directly request the tool execution from server
        result = await self.session.call_tool(tool_name, parameters)
        return result
