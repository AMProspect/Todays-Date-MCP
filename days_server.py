from mcp.server.fastmcp import FastMCP
from days import getDate

mcp = FastMCP("days_server")

@mcp.tool()
async def get_date() -> str:
    """Gets Todays Data.
 
    Args:
        None
    """
    return getDate()


if __name__ == "__main__":
    mcp.run(transport='stdio')