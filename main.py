from fastmcp import FastMCP
import random
import json

#Create the FastMCP server instance
mcp = FastMCP("Simple Calculator Server")

@mcp.tool
def add(a: int, b: int) -> int:
    """
    Add 2 numbers together.
    Args:
        a: 1st number
        b: 2nd number
    Returns:
        The sum of a and b
    """
    return a+b

@mcp.tool
def random_num(min_val: int = 1, max_val: int = 100) -> int:
    """
    Generate a random number within a range.
    Args:
        min_val: Min value (default: 1)
        max_val: Max value (default: 100)
    Returns:
        A random integer between min_val and max_val
    """
    return random.randint(min_val, max_val)

@mcp.resource("info://server")
def server_info() -> str:
    """Get info about this server"""
    info = {
        "name": "Simple calculator server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add", "random_number"],
    }
    return json.dumps(info, indent=2)

if __name__== "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
    