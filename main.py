import logging
from mcp.server.fastmcp import FastMCP, Context
from my_tool.math_tools import plus_function, subtract_function
from my_resource.my_doc import read_file_function, read_file_function_dynamic
from my_prompt.msg_prompt import error_prompt, hello, sys_prompt_func, cal_func
from mcp.server.session import ServerSession
from my_simple.sample_file import my_sample

# ---------------------------------------------------
# ✅ LOGGING SETUP
# ---------------------------------------------------
logger = logging.getLogger("mcp_plus_tool")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)

# ---------------------------------------------------
# ✅ APP SETUP
# ---------------------------------------------------
app = FastMCP(name="My_MCP_Server", stateless_http=False)

# ---------------------------------------------------
# ✅ TOOL FUNCTION (plus_tool)
# ---------------------------------------------------
async def plus_tool(a: int, b: int):
    logger.info(f"🔧 TOOL CALLED: plus_tool({a}, {b})")
    result = a + b
    logger.info(f"✅ TOOL RESULT: {result}")
    return f"The sum of {a} and {b} is {result}"

# ---------------------------------------------------
# ✅ TOOLS
# ---------------------------------------------------
@app.tool(name="plus", description="plus function tool.", title="Math plus function")
async def tool_plus(n1: int, n2: int, ctx: Context[ServerSession, None]) -> str:
    """This is plus function tool."""
    await ctx.info("🧮 Starting plus tool...")
    logger.info(f"🧮 Starting plus tool with {n1} and {n2}")

    # Call the tool
    res = await plus_tool(n1, n2)
    logger.info(f"📊 plus_tool returned: {res}")

    await ctx.info("✅ Task completed successfully")
    return res


@app.tool(name="subtract", description="subtract function tool.", title="Math subtract function")
async def tool_subtract(n1: int, n2: int, ctx: Context[ServerSession, None]) -> str:
    """This is subtract function tool."""
    await ctx.debug(f"Debug: Processing {n1} and {n2}")
    await ctx.info("Info: Starting process")
    await ctx.warning("Warning: This is experimental")
    await ctx.error("Error: (This is just a demo)")

    logger.info(f"➖ subtract_tool called with {n1} and {n2}")
    result = subtract_function(n1, n2)
    logger.info(f"✅ subtract_tool result: {result}")
    return result

# ---------------------------------------------------
# ✅ RESOURCES
# ---------------------------------------------------
@app.resource("file://doc/my_python_file.py", mime_type="text/x-python")
def read_file():
    return read_file_function()


@app.resource("file://doc/{path}", mime_type="text/plain", description="Dynamic file reader resource.")
async def read_file_dynamic(path: str):
    return read_file_function_dynamic(path)

# ---------------------------------------------------
# ✅ PROMPTS
# ---------------------------------------------------
@app.prompt()
def hello_prompt(user_name: str, query: str = None):
    return hello(user_name, query)


@app.prompt()
def user_error_prompt(error: str):
    return error_prompt(error)

@app.prompt()
async def sys_prompt(field:str):
    return sys_prompt_func(field)

@app.prompt()
async def cal_prompt(n1:int,n2:int,sign:str):
    return cal_func(n1, n2, sign)

# ---------------------------------------------------
# ✅ STREAMABLE HTTP APP ENTRY POINT
# ---------------------------------------------------
mcp_app = app.streamable_http_app()


# # main.py
# from mcp.server.fastmcp import FastMCP, Context
# from my_tool.math_tools import plus_function, subtract_function
# from my_resource.my_doc import read_file_function, read_file_function_dynamic
# from my_prompt.error_prompt import error_prompt, hello
# from mcp.server.session import ServerSession
# from my_simple.sample_file import my_sample

# # ---------------------------------------------------
# # ✅ APP SETUP
# # ---------------------------------------------------
# app = FastMCP(name="My_MCP_Server", stateless_http=False)

# # ---------------------------------------------------
# # ✅ TOOLS
# # ---------------------------------------------------
# @app.tool(name="plus", description="plus function tool.", title="Math plus function")
# async def tool_plus(n1: int, n2: int, ctx: Context[ServerSession, None]) -> str:
#     """This is plus function tool."""
#     await ctx.info("Info: Starting Tool")
#     prompt = plus_function(n1, n2)
#     await ctx.info("Info: Tool ne answer create ker di...")
#     res = await my_sample(ctx, prompt)
#     await ctx.info("Info: Task completed")
#     return res


# @app.tool(name="subtract")
# async def tool_subtract(n1: int, n2: int, ctx: Context[ServerSession, None]) -> str:
#     """This is subtract function tool."""
#     await ctx.debug(f"Debug: Processing \"{n1} and {n2}\"")
#     await ctx.info("Info: Starting process")
#     await ctx.warning("Warning: This is experimental")
#     await ctx.error("Error: (This is just a demo)")
#     return subtract_function(n1, n2)


# # ---------------------------------------------------
# # ✅ RESOURCES
# # ---------------------------------------------------
# @app.resource("file://doc/my_python_file.py", mime_type="text/x-python")
# def read_file():
#     return read_file_function()


# @app.resource("file://doc/{path}", mime_type="text/plain", description="Dynamic file reader resource.")
# async def read_file_dynamic(path: str):
#     return read_file_function_dynamic(path)


# # ---------------------------------------------------
# # ✅ PROMPTS
# # ---------------------------------------------------
# @app.prompt()
# def hello_prompt(user_name: str, query: str = None):
#     return hello(user_name, query)


# @app.prompt()
# def user_error_prompt(error: str):
#     return error_prompt(error)


# # ---------------------------------------------------
# # ✅ STREAMABLE HTTP APP ENTRY POINT
# # ---------------------------------------------------
# mcp_app = app.streamable_http_app()
