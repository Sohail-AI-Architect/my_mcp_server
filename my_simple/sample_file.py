from mcp.types import SamplingMessage, TextContent
from mcp.server.fastmcp import Context

async def my_sample(ctx: Context, prompt):
    result = await ctx.session.create_message(messages=[SamplingMessage(
        role="user", content=TextContent(type="text", text=prompt)
    )], max_tokens=100)

    if result.content.type == "text":
        return result.content.text
    return str(result.content)
