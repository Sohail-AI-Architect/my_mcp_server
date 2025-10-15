# my_prompt/error_prompt.py
from mcp.server.fastmcp.prompts import base

def hello(user_name: str, query: str = None):
    """This is hello prompt."""
    return f"Hello! my name is {user_name}, my query is {query}"


def error_prompt(error: str):
    """This function for error debuging."""
    return [
        base.UserMessage(content="I am facting some error..."),
        base.UserMessage(content=error),
        base.AssistantMessage(content="I will help you for debug that."),
    ]

def sys_prompt_func(field:str):
    return [
        base.UserMessage(content=f"Your are a {field} teacher.")
    ]

def cal_func(n1:int,n2:int,sign:str):
    return f"{sign} {n1} into {n2}"